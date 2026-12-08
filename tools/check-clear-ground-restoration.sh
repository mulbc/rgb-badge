#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
repo_root="$(git rev-parse --show-toplevel)"
kicad_python=/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3
python3 "$repo_root/tools/check-clear-ground-restoration-plan.py"
"$kicad_python" "$repo_root/tools/check-clear-ground-restoration.py"
