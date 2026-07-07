@echo off
echo Memulai Environment Simulasi Drone...

:: 1. Membuka ArduPilot SITL di terminal WSL
start wsl -d Ubuntu-22.04 -e bash -ic "sim_vehicle.py -v ArduCopter -f gazebo-iris --out 127.0.0.1:14551; exec bash"

:: 2. Jeda 5 detik agar SITL siap
timeout /t 5

:: 3. Membuka Gazebo via ROS 2 di terminal WSL (dengan arena + drone iris)
start wsl -d Ubuntu-22.04 -e bash -ic "ros2 launch gazebo_ros gazebo.launch.py world:=/home/ubuntu/ardupilot_gazebo/worlds/iris_arducopter_grass.world; exec bash"

:: 4. Jeda 5 detik agar physics engine Gazebo termuat
timeout /t 5

:: 5. Membuka Mission Planner
start "" "C:\Program Files (x86)\Mission Planner\MissionPlanner.exe"