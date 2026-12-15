# Open World — Motion Grafis Islami

Contoh dunia terbuka (open world) motion graphics Islami yang dirender
di GitHub Actions: karakter manusiawi ber-thobe biru berjalan menyusuri
jalan batu desa Islami (rumah plester, masjid berkubah, menara, pohon
kurma, pagar kayu, lentera jalan) dengan gerakan jalan dari data
motion capture manusia asli. Format vertikal Reels/Shorts 1080×1920,
96 frame @24fps = 4 detik, kamera mengikuti karakter dari depan 3/4.

## Isi repo

| File | Isi |
|---|---|
| `open-world.blend` | Scene lengkap: karakter + rig + desa + kamera + animasi jalan. Tekstur packed, <25 MB |
| `render_github.py` | Script render per chunk lewat env `FRAME_AWAL`, `FRAME_AKHIR`, `OUTPUT_DIR`, `SAMPLES` |
| `.github/workflows/render.yml` | Workflow render 8 chunk × 12 frame paralel di GitHub Actions |
| `buat_paket.py` | Script membangun ulang `open-world.blend` dari karakter master + dunia desa (referensi) |
| `kontak.png` | Bukti render lokal frame 1 & 48 ukuran penuh 1080×1920 |

## Render di GitHub Actions

1. Buka tab **Actions** → workflow **Render Open World Motion Grafis
   Islami** → **Run workflow**.
2. Delapan job berjalan paralel, masing-masing meng-install Blender
   4.5.0 lalu me-render 12 frame (Cycles CPU, 16 samples + denoising).
3. Setelah selesai, unduh artifact `frames-1` … `frames-8` dari
   halaman run (tersimpan 7 hari), gabungkan semua PNG berurutan
   menjadi video, misalnya:

```bash
ffmpeg -framerate 24 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p open-world.mp4
```

Render lokal satu chunk:

```bash
FRAME_AWAL=1 FRAME_AKHIR=12 blender -b --python render_github.py
```

## Karakter (bisa dipakai berulang)

Karakter adalah aktor tetap Motion Grafis Islami: pria dewasa
berjenggot, peci kopiah, thobe Bright Blue `#579BCE` berdetail kerah
shanghai/kancing emas/jahitan, sirwal navy, sandal jepit kulit.
Di dalam `open-world.blend` tersimpan:

- **Rig Rigify** (404 tulang) dengan kontrol utama `root`, `torso`,
  `hips`, `chest`, `neck`, `head`, `shoulder.L/R`, `hand_ik.L/R` +
  pole siku, `foot_ik.L/R` + pole lutut, jari FK, IK/FK switch,
  properti `mode_duduk`, shape key `Kedip` dan kibar hem
  `KibarA/KibarB/KibarDepan`.
- **Pose library**: `POSE_Idle`, `POSE_Berdoa` (telapak menengadah),
  `POSE_Melambai`, `POSE_DudukBersila`, `POSE_JalanContact`,
  `POSE_BerdiriSalam`.
- **Action gerak** (24 fps): `Walk_Mocap` (jalan loop 4 dtk),
  `Idle_Hidup` (napas + kedip), `Wave` (melambai 2 dtk), `Dua`
  (berdoa 3 dtk). Tiap action punya pasangan `*_ShapeKey` untuk
  kedip + kibar hem, dipasang ke shape keys objek `Karakter` dan
  `ThobeSatu`.

Cara pakai ulang di scene lain: **File > Append** dari
`open-world.blend` > **Collection** > `KARAKTER_MotionGrafisIslami`,
lalu append **Action** yang dibutuhkan, pilih `RigKarakter` >
**Pose Mode** > **Action Editor** > pilih pose/action. Karakter
berdiri di titik asal menghadap −Y, kaki di z=0; pindahkan dengan
tulang `root` atau empty induk. `Walk_Mocap` berjalan di tempat —
gerakkan induknya maju ±0,66 m/s agar kaki tidak sliding (di scene
contoh ini empty `GerakKarakter` sudah dianimasikan sejauh itu dan
kamera mengikutinya).

## Lisensi & kredit

- **Karakter dasar**: MPFB2 / MakeHuman — aset MakeHuman System
  Assets berlisensi **CC0** (domain publik). Bentuk, pakaian, detail,
  dan rig dibuat khusus untuk project ini.
- **Gerakan jalan**: CMU Graphics Lab Motion Capture Database
  (mocap.cs.cmu.edu), subjek 07 jalan `07_01`, konversi BVH cgspeed.
  Data CMU bebas dipakai untuk riset dan komersial.
- **Rig**: Rigify, addon bawaan Blender (GPL). File `.blend` hasil
  karya sendiri; Blender-nya sendiri berlisensi GPL.
- Dunia desa, material prosedural, dan script di repo ini karya
  project Motion Grafis Islami.
