#!/bin/bash
set -e

echo "========================================================================="
echo ""
echo "  ABUS Updater [Version 4.0 - uv]"
echo "  contact: abus.aikorea@gmail.com"
echo ""
echo "========================================================================="
echo ""

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Setup paths
INSTALL_DIR="$SCRIPT_DIR/installer_files"
INSTALL_ENV_DIR="$INSTALL_DIR/env"
UV_DIR="$INSTALL_DIR/uv"
UV_EXE="$UV_DIR/uv"

# Set temp directories
export TMP="$INSTALL_DIR"
export TEMP="$INSTALL_DIR"

# keep everything project-local (no global uv/python/cache pollution)
export UV_PYTHON_INSTALL_DIR="$INSTALL_DIR/python"
export UV_CACHE_DIR="$INSTALL_DIR/uv-cache"
export UV_PROJECT_ENVIRONMENT="$INSTALL_ENV_DIR"

# network resilience for restricted/corporate networks, where large wheels often fail with
# "connection reset": fewer parallel downloads, longer timeout, more retries (user-set values win)
export UV_CONCURRENT_DOWNLOADS="${UV_CONCURRENT_DOWNLOADS:-4}"
export UV_HTTP_TIMEOUT="${UV_HTTP_TIMEOUT:-300}"
export UV_HTTP_RETRIES="${UV_HTTP_RETRIES:-10}"

# environment isolation
export PYTHONNOUSERSITE=1
unset PYTHONPATH
unset PYTHONHOME

# Check if uv exists
if [ ! -f "$UV_EXE" ]; then
    echo "uv not found. Please run start.sh first to set up the environment."
    exit 1
fi

# figure out the GPU choice: GPU_CHOICE env var > saved choice > default CPU
SAVED_CHOICE_FILE="$INSTALL_DIR/gpu_choice.txt"
if [ -z "$GPU_CHOICE" ] && [ -f "$SAVED_CHOICE_FILE" ]; then
    GPU_CHOICE="$(cat "$SAVED_CHOICE_FILE")"
fi
GPU_CHOICE="$(echo "${GPU_CHOICE:-C}" | tr '[:lower:]' '[:upper:]')"
echo "$GPU_CHOICE" > "$SAVED_CHOICE_FILE"

if [ "$GPU_CHOICE" == "G" ]; then
    SYNC_EXTRA="gpu"
else
    SYNC_EXTRA="cpu"
fi
echo "Updating environment (extra: $SYNC_EXTRA) from uv.lock ..."

# update the environment to exactly match the committed lockfile
SYNC_OK=0
for SYNC_TRY in 1 2 3; do
    if "$UV_EXE" sync --frozen --extra "$SYNC_EXTRA"; then
        SYNC_OK=1
        break
    fi
    if [ "$SYNC_TRY" -lt 3 ]; then
        echo ""
        echo "Download interrupted (attempt $SYNC_TRY/3). Retrying in 10 seconds; finished downloads are kept in the cache..."
        sleep 10
    fi
done
if [ "$SYNC_OK" != "1" ]; then
    echo ""
    echo "Environment update failed after 3 attempts."
    echo "This is usually a network problem (firewall, proxy or unstable connection)."
    echo "Run update.sh again to resume: packages already downloaded are not downloaded again."
    exit 1
fi

echo ""
echo "Update finished successfully."
