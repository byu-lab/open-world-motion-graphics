# Render chunk open-world.blend (dipakai GitHub Actions & lokal).
# Env: FRAME_AWAL (default 1), FRAME_AKHIR (default 96),
#      OUTPUT_DIR (default hasil/frames), SAMPLES (default 16)
# Contoh: FRAME_AWAL=1 FRAME_AKHIR=12 blender -b --python render_github.py
import bpy, os, time

BASE = os.path.dirname(os.path.abspath(__file__))
BLEND = os.path.join(BASE, "open-world.blend")
AWAL = int(os.environ.get("FRAME_AWAL", "1"))
AKHIR = int(os.environ.get("FRAME_AKHIR", "96"))
OUT = os.environ.get("OUTPUT_DIR", os.path.join("hasil", "frames"))
if not os.path.isabs(OUT):
    OUT = os.path.join(BASE, OUT)
SAMPLES = int(os.environ.get("SAMPLES", "16"))

bpy.ops.wm.open_mainfile(filepath=BLEND)
scene = bpy.context.scene
scene.frame_start = AWAL
scene.frame_end = AKHIR
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
os.makedirs(OUT, exist_ok=True)
scene.render.filepath = os.path.join(OUT, "frame_")
print("RENDER frame %d-%d -> %s (samples %d, %dx%d)" % (
    AWAL, AKHIR, OUT, SAMPLES,
    scene.render.resolution_x, scene.render.resolution_y))
t0 = time.time()
bpy.ops.render.render(animation=True)
print("SELESAI %d frame dalam %.1f detik (%.1f dtk/frame)" % (
    AKHIR - AWAL + 1, time.time() - t0,
    (time.time() - t0) / (AKHIR - AWAL + 1)))
