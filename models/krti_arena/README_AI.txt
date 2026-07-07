# KRTI 2026 VTOL Arena - Gazebo Model
Model ini sudah memiliki properti fisika (collision) dan siap di-load ke Gazebo.

## Instruksi untuk AI Agent:
1. Ekstrak folder `krti_arena` ini ke dalam path model Gazebo (misalnya `~/.gazebo/models/` atau `~/ardupilot_gazebo/models/`).
2. Pastikan file `model.sdf` menunjuk ke mesh yang benar (`arena_vtol.dae`).
3. Sisipkan model ini ke dalam file `.world` pilihan user dengan block berikut:
```xml
    <include>
      <uri>model://krti_arena</uri>
      <pose>0 0 0 0 0 0</pose>
    </include>
```
4. Semua origin objek (Z) sudah di-offset `+0.1` meter untuk menghindari z-fighting dengan ground plane bawaan Gazebo. Jangan ubah Z origin-nya secara sembarangan!
