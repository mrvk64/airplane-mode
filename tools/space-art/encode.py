# encode.py (inside Blender): <folder of pngs> <out.mp4> <fps> <crf> : makes a small H.264 film from numbered pictures
import bpy, sys, os
src, out, fps, crf = sys.argv[sys.argv.index('--') + 1:][:4]
fs = sorted(f for f in os.listdir(src) if f.endswith('.png'))
sc = bpy.context.scene; im = bpy.data.images.load(os.path.join(src, fs[0])); w, h = im.size[:]
sc.sequence_editor_create(); se = sc.sequence_editor; col = se.strips if hasattr(se, 'strips') else se.sequences
st = col.new_image('f', os.path.join(src, fs[0]), 1, 1)
for f in fs[1:]: st.elements.append(f)
try: st.frame_final_duration = len(fs)
except Exception: pass
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.fps = int(fps); r.fps_base = 1; r.use_sequencer = True
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.display_settings.display_device = 'sRGB'
try: sc.sequencer_colorspace_settings.name = 'sRGB'
except Exception as e: print('AM_NOTE', e)
sc.frame_start, sc.frame_end = 1, len(fs)
ims = r.image_settings
try: ims.media_type = 'VIDEO'
except Exception: pass
ims.file_format = 'FFMPEG'
f = r.ffmpeg; f.format = 'MPEG4'; f.codec = 'H264'; f.audio_codec = 'NONE'; f.gopsize = 48
f.constant_rate_factor = crf if not crf.isdigit() else 'MEDIUM'; f.ffmpeg_preset = 'BEST'
r.filepath = out; r.use_file_extension = False
bpy.ops.render.render(animation=True)
print('AM_FILM', os.path.basename(out), len(fs), 'frames', w, h, '%.0f KB' % (os.path.getsize(out) / 1024))
