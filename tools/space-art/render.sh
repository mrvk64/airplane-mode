#!/bin/bash
# render.sh <script.py> args...   runs Blender quietly in the background mode and shows only my own lines and errors
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
S="$1"; shift
"$B" --background --factory-startup --python "E:/ClaudeWork/airplane-mode/space/art/$S" -- "$@" 2>&1 | grep -E --line-buffered "AM_|Error|Traceback|File \"E|^\s+(raise|return)|not found|Exception" | grep -v --line-buffered "CUEW"
