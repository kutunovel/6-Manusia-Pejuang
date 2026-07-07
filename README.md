# KRTI VTOL 2026 - Gazebo Environment

Repositori ini berisi environment simulasi Gazebo untuk drone KRTI 2026. File fisik, tekstur, collision, dan world sudah disertakan dan dioptimasi.

## Struktur Repositori
- `models/krti_arena/`: Folder model lengkap dengan file DAE (collision + visual) & SDF.
- `worlds/iris_arducopter_grass.world`: File world Gazebo yang sudah meng-*include* map KRTI Arena dan spawn drone.
- `MulaiDroneVTOL2026.bat`: Script *Windows batch* untuk memulai ROS 2, SITL Ardupilot, Gazebo, dan Mission Planner secara berurutan.

## Cara Install / Pakai
1. Copy folder `models/krti_arena` ke dalam path model Gazebo (contoh: `~/ardupilot_gazebo/models/` atau `~/.gazebo/models/`).
2. Copy file `worlds/iris_arducopter_grass.world` ke dalam path worlds (contoh: `~/ardupilot_gazebo/worlds/`).
3. (Khusus pengguna Windows dengan WSL): Kamu bisa jalankan file `MulaiDroneVTOL2026.bat` secara langsung, asalkan path WSL dan Mission Planner milikmu sesuai dengan yang ada di script.

### Catatan Fisika/Collision
- Origin `Z` dari model arena ini sengaja di-offset sebesar `+0.1m` untuk menghindari *Z-fighting* (flickering dan lag physics) akibat bertabrakan secara co-planar dengan *ground plane* bawaan Gazebo.
- ArUco marker berada di elevasi `Z = 0.105m`.
- Jangan mengubah root collision Z jika tidak diperlukan, karena dapat merusak performa *physics engine* Gazebo (ODE).
