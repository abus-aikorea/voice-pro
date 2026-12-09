import gradio as gr
import pysubs2
import re
import time
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests

from app.abus_genuine import *
from app.abus_path import *
from app.abus_text import *
from app.abus_nlp_spacy import *
from app.abus_translate_google_web import GoogleWebTranslator

import structlog
logger = structlog.get_logger()

# 무료 번역 경로:
#   1) GoogleWebTranslator - translate.google.com 웹페이지가 쓰는 내부 호출. 여러 줄을 한 요청에
#      묶어 보내므로 자막 한 편이 요청 몇 번으로 끝나고, /m 페이지가 차단된 네트워크에서도 동작한다.
#   2) 묶음이 실패하거나 줄 수가 어긋나면 그 묶음만 한 줄씩 다시 요청한다.
#   3) 한 줄 요청도 실패하면 기존 deep-translator(GoogleTranslator, translate.google.com/m)로 넘어간다.
# 회사망 등의 보안장비가 요청을 간헐적으로 거부(레이트리밋)하는 환경 대응: 요청 간 소량 간격 +
# 거부 시 지수 백오프 재시도.
REQUEST_INTERVAL = 0.2   # 각 요청 사이 간격(초) — 레이트리밋 유발 완화
MAX_RETRIES = 4          # 요청당 재시도 횟수 (백오프: 2, 4, 8초)
# 재시도를 모두 소진하고도 TooManyRequests로 실패한 요청이 연속 이만큼이면 Google이 이 네트워크(IP)를
# 차단한 것으로 보고(google.com/sorry CAPTCHA 페이지) 나머지 요청을 중단한다. 그대로 두면
# 라인당 ~14초씩 헛되이 기다려 124줄 자막에 30분 가까이 걸린다.
BLOCK_ABORT_AFTER = 2
BLOCKED_MESSAGE = ("Google Translate is refusing all requests from your network (blocked as unusual traffic), "
                   "so translation was stopped and the remaining lines were kept in the original language. "
                   "Try again later or from another network, or set up Azure Translator in .env "
                   "(free tier: 2 million characters per month).")
RATE_LIMIT_MESSAGE = ("Some lines could not be translated and were kept in the original language. "
                      "The translation service may be rate-limited by your network - please try again later.")


class DeepTranslator:
    def __init__(self) -> None:
        self.translator = GoogleTranslator(source='auto', target='en')
        self.web_translator = GoogleWebTranslator()
        self.languages_dict = GoogleTranslator().get_supported_languages(as_dict=True)


    def get_languages(self) -> list:
        capitalized_keys = [key.capitalize() for key in self.languages_dict.keys()]
        return capitalized_keys

    def get_language_code(self, language_name) -> str:
        search_name = language_name.lower()
        for key, value in self.languages_dict.items():
            if key.lower() == search_name:
                return value
        return "en"

    def get_language_value(self, language_name):
        search_name = language_name.lower()
        for key, value in self.languages_dict.items():
            if key.lower() == search_name:
                return key
        return None


    @staticmethod
    def _translate_with_retry(request):
        """레이트리밋으로 인한 간헐적 연결 거부를 지수 백오프로 흡수한다. request: 인자 없는 호출."""
        delay = 2
        for attempt in range(MAX_RETRIES):
            try:
                result = request()
                time.sleep(REQUEST_INTERVAL)
                return result
            except Exception as e:
                if attempt == MAX_RETRIES - 1:
                    raise
                logger.warning(f"[abus_translate_deep.py] translate retry {attempt + 1}/{MAX_RETRIES - 1} in {delay}s - {e}")
                time.sleep(delay)
                delay *= 2

    @staticmethod
    def _warn_failures(failed_count: int, total: int, blocked: bool):
        if failed_count <= 0:
            return
        if blocked:
            gr.Warning(f"({failed_count}/{total}) " + i18n(BLOCKED_MESSAGE), duration=None)
        else:
            gr.Warning(f"({failed_count}/{total}) " + i18n(RATE_LIMIT_MESSAGE), duration=None)

    def _translate_one(self, text: str, source_code: str, target_code: str, fallback: GoogleTranslator) -> str:
        """한 줄 번역: 웹 경로 → 실패 시 deep-translator(/m). 둘 다 실패하면 마지막 예외를 올린다."""
        try:
            return self.web_translator.translate(text, source_code, target_code)
        except Exception as e:
            logger.debug(f"[abus_translate_deep.py] _translate_one - web path failed ({e}); trying deep-translator")
        return fallback.translate(text)

    def _translate_lines(self, lines: list, source_code: str, target_code: str, progress, desc: str):
        """여러 줄을 번역한다. 반환: (번역 결과 리스트 - 실패한 줄은 원문, 실패 수, 차단 여부)"""
        results = list(lines)
        fallback = GoogleTranslator(source=source_code, target=target_code)
        failed_count = 0
        blocked_streak = 0

        for batch in progress.tqdm(self.web_translator.make_batches(lines), desc=desc):
            if blocked_streak >= BLOCK_ABORT_AFTER:
                failed_count += len(batch)  # 차단 판정 후에는 요청하지 않고 원문 유지
                continue

            texts = [lines[i] for i in batch]
            try:
                translated = self._translate_with_retry(lambda: self.web_translator.translate_lines(texts, source_code, target_code))
                for i, t in zip(batch, translated):
                    results[i] = t or lines[i]
                blocked_streak = 0
                logger.debug(f"[abus_translate_deep.py] _translate_lines - batch of {len(batch)} lines translated")
                continue
            except Exception as e:
                if isinstance(e, TooManyRequests):
                    blocked_streak += 1
                logger.warning(f"[abus_translate_deep.py] _translate_lines - batch of {len(batch)} lines failed ({e}); retrying line by line")

            for i in batch:
                if blocked_streak >= BLOCK_ABORT_AFTER:
                    failed_count += 1
                    continue
                try:
                    translated = self._translate_with_retry(lambda: self._translate_one(lines[i], source_code, target_code, fallback))
                    results[i] = translated or lines[i]
                    blocked_streak = 0
                except Exception as e:
                    logger.error(f"Translation error for text '{lines[i]}': {e}")
                    failed_count += 1  # 에러 발생 시 원본 텍스트 유지
                    blocked_streak = blocked_streak + 1 if isinstance(e, TooManyRequests) else 0

            if blocked_streak >= BLOCK_ABORT_AFTER:
                logger.error("[abus_translate_deep.py] _translate_lines - Google is blocking this network; skipping the remaining lines")

        return results, failed_count, blocked_streak >= BLOCK_ABORT_AFTER


    def translate_text(self, source_lang: str, target_lang: str, text: str, progress=gr.Progress()) -> str:
        source_code = self.get_language_code(source_lang)
        target_code = self.get_language_code(target_lang)

        self.translator.source = source_code
        self.translator.target = target_code

        # line 끝 마침표 확인
        use_punctuation = AbusText.has_ending_marks([text])

        # 텍스트를 문장 단위로 분리 (한 줄 = 한 문장으로 묶음 요청에 넣는다)
        sentences = AbusText.split_into_sentences(text, use_punctuation)
        lines = [" ".join(s.split()) for s in sentences]

        translated_sentences, failed_count, blocked = self._translate_lines(
            lines, source_code, target_code, progress, "Translating sentences...")
        self._warn_failures(failed_count, len(sentences), blocked)
        logger.debug(f"[abus_translate_deep.py] translate_text - {source_code} -> {target_code}: {len(lines)} sentences, {failed_count} failed")

        # 번역된 문장들을 다시 하나의 텍스트로 결합
        final_text = ' '.join(s for s in translated_sentences if s)
        return final_text

    def translate_file(self, source_lang: str, target_lang: str, subtitle_file_path: str, output_file_path: str, progress=gr.Progress()):
        tts_source_file = path_add_postfix(subtitle_file_path, f"-{source_lang}", ".srt")

        # AbusText.process_subtitle_for_tts(subtitle_file_path, tts_source_file)
        AbusSpacy.process_subtitle_for_tts(subtitle_file_path, tts_source_file)

        source_code = self.get_language_code(source_lang)
        target_code = self.get_language_code(target_lang)
        logger.debug(f"[abus_translate_deep.py] translate_file {source_code}: {subtitle_file_path} -> {target_code}: {output_file_path}")

        # Load subtitles using pysubs2
        subs = pysubs2.load(tts_source_file)

        # 자막 한 줄 = 요청 한 줄 (자막 내부 줄바꿈은 공백으로 펴서 줄 수가 어긋나지 않게 한다)
        lines = [" ".join(event.plaintext.split()) if event.text else "" for event in subs]
        translated, failed_count, blocked = self._translate_lines(lines, source_code, target_code, progress, 'Translate...')

        for event, text, translated_text in zip(subs, lines, translated):
            if text and translated_text and translated_text != text:
                event.text = translated_text
                logger.debug(f"[abus_translate_deep.py] translate_file : text       - {text}")
                logger.debug(f"[abus_translate_deep.py] translate_file : translated - {translated_text}")

        self._warn_failures(failed_count, len(subs), blocked)

        # Save the translated subtitles
        subs.save(output_file_path)
        cmd_delete_file(tts_source_file)
