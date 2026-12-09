"""Free Google translation through the endpoint the translate.google.com web page calls.

deep-translator scrapes the mobile page (translate.google.com/m), which Google now often
answers with its "unusual traffic" CAPTCHA (google.com/sorry), especially from shared
corporate IPs. The web app itself talks to an internal RPC (batchexecute, rpcid MkEWBc);
that endpoint keeps working where /m is blocked, and it accepts many lines in one request,
so a whole subtitle needs only a handful of requests.

This is an unofficial endpoint: if Google changes its format, GoogleWebFormatError is raised
and callers fall back to deep-translator.
"""
import json

import requests
from deep_translator.exceptions import TooManyRequests

import structlog
logger = structlog.get_logger()


API_URL = "https://translate.google.com/_/TranslateWebserverUi/data/batchexecute"
RPC_ID = "MkEWBc"
HEADERS = {
    "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
}
TIMEOUT = 30

# Google's web UI accepts up to 5000 characters; stay well below it.
BATCH_MAX_CHARS = 3000
BATCH_MAX_LINES = 50

# languages written without spaces between sentences
NO_SPACE_LANGS = ("ja", "zh", "th", "lo", "km", "my")


class GoogleWebFormatError(RuntimeError):
    """The response did not have the expected shape (endpoint changed or line count mismatch)."""


class GoogleWebTranslator:
    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def translate(self, text: str, source: str = "auto", target: str = "en") -> str:
        inner = json.dumps([[text, source, target, True], [None]])
        f_req = json.dumps([[[RPC_ID, inner, None, "generic"]]])
        response = self.session.post(API_URL, params={"rpcids": RPC_ID, "rt": "c"},
                                     data={"f.req": f_req}, timeout=TIMEOUT)
        if response.status_code == 429:
            raise TooManyRequests()
        response.raise_for_status()

        payload = None
        for line in response.text.splitlines():
            if line.startswith(f'[["wrb.fr","{RPC_ID}"'):
                payload = json.loads(json.loads(line)[0][2])
                break
        try:
            segments = [seg[0] for seg in payload[1][0][0][5]]
        except (TypeError, IndexError, KeyError) as e:
            raise GoogleWebFormatError(f"unexpected response format: {response.text[:200]!r}") from e
        return self._join_segments(segments, target)

    def translate_lines(self, lines: list, source: str = "auto", target: str = "en") -> list:
        """Translate several single-line texts in ONE request (joined with newlines).

        Raises GoogleWebFormatError when the number of lines that come back differs,
        so the caller can retry those lines one by one.
        """
        if len(lines) == 1:
            return [self.translate(lines[0], source, target)]
        result = self.translate("\n".join(lines), source, target).split("\n")
        if len(result) != len(lines):
            raise GoogleWebFormatError(f"line count mismatch: sent {len(lines)}, got {len(result)}")
        return [r.strip() for r in result]

    @staticmethod
    def make_batches(texts: list) -> list:
        """Group indices of non-empty texts into batches that respect the size limits."""
        batches, current, size = [], [], 0
        for i, text in enumerate(texts):
            if not text:
                continue
            if current and (len(current) >= BATCH_MAX_LINES or size + len(text) + 1 > BATCH_MAX_CHARS):
                batches.append(current)
                current, size = [], 0
            current.append(i)
            size += len(text) + 1
        if current:
            batches.append(current)
        return batches

    @staticmethod
    def _join_segments(segments: list, target: str) -> str:
        # Google splits the result per sentence; a new line arrives as a leading "\n".
        sep = "" if target.lower().startswith(NO_SPACE_LANGS) else " "
        out = ""
        for seg in segments:
            if out and not seg.startswith("\n") and not out.endswith("\n"):
                out += sep
            out += seg
        return out.strip()
