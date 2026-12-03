#!/bin/bash
# Genera la versión web (WebAssembly) del juego en build/web
set -e
pip install pygbag
python -m pygbag --build .
