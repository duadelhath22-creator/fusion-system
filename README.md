# ROS 2 Multi-Sensor Fusion Monitoring System

This repository contains a standalone ROS 2 Humble package written in Python that implements a real-time sensor fusion monitoring system using multi-topic publisher/subscriber communication.

## ⚙️ Prerequisites

* Ubuntu 22.04 LTS (WSL 2)
* ROS 2 Humble Hawksbill
* Python 3.10+

## 🚀 How to Build and Run

1. Create a workspace directory and navigate to the `src` folder:

```bash
mkdir -p ~/sinro_project_ws/src
cd ~/sinro_project_ws/src
```

2. Clone this repository directly into the `src` folder:

```bash
git clone https://github.com/duadelhath22-creator/fusion_system.git
```

3. Build and source the workspace:

```bash
cd ~/sinro_project_ws
colcon build --packages-select fusion_system
source install/setup.bash
```

4. Run the IMU Sensor Node in Terminal 1:

```bash
ros2 run fusion_system imu
```

5. Run the Lidar Sensor Node in Terminal 2:

```bash
ros2 run fusion_system lidar
```

6. Run the Sensor Fusion Hub in Terminal 3:

```bash
ros2 run fusion_system hub
```

## 📊 Expected Output Logs

When all nodes are running simultaneously, the Sensor Fusion Hub aggregates telemetry from both sensors and evaluates safety conditions in real time.

### Terminal 1 (IMU Sensor Node)

```text
[INFO] [imu_sensor]: IMU Sensor Node Started.
[INFO] [imu_sensor]: Published Tilt: 12.4°
[INFO] [imu_sensor]: Published Tilt: 32.5°
[INFO] [imu_sensor]: Published Tilt: 34.1°
```

### Terminal 2 (Lidar Sensor Node)

```text
[INFO] [lidar_sensor]: Lidar Proximity Node Started.
[INFO] [lidar_sensor]: Published Proximity: 1.84 m
[INFO] [lidar_sensor]: Published Proximity: 0.28 m
[INFO] [lidar_sensor]: Published Proximity: 0.18 m
```

### Terminal 3 (Sensor Fusion Hub)

```text
[INFO] [sensor_fusion_hub]: Started.
[INFO] [sensor_fusion_hub]: ⚙️ Status OK | Tilt: 12.4° | Proximity: 1.84m
[WARN] [sensor_fusion_hub]: 🚧 HAZARD: Obstacle detected: 0.28m
[WARN] [sensor_fusion_hub]: ⚠️ HAZARD: High Tilt Angle detected: 32.5°
[FATAL] [sensor_fusion_hub]: 💥 DANGER: High Tilt (34.1°) AND Obstacle (0.18m)!
```

