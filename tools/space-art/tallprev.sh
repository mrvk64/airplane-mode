# Rough tall previews on the processor: tallprev.sh <threads> <names...>
T=$1; shift
"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --factory-startup -t $T --python E:/ClaudeWork/airplane-mode/space/art/tallshots.py -- E:/ClaudeWork/airplane-mode/space/out/tallprev 200 320 20 cpu "$@" 2>&1 | grep -E "AM_|Error|Traceback|File \"E" | grep -v CUEW
