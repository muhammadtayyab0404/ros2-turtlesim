
# 🤖 ROS 2 Turtlesim – Robotics Development

<p align="center">
  <strong>Exploring Robot Control, Communication & Simulation with ROS 2 and Python</strong>
</p>

<p align="center">
  ![ROS 2](https://img.shields.io/badge/ROS_2-Humble-blue?logo=ros)
  ![Python](https://img.shields.io/badge/Python-3.x-yellow?logo=python)
  ![Ubuntu](https://img.shields.io/badge/Ubuntu-Linux-orange?logo=ubuntu)
  ![Robotics](https://img.shields.io/badge/Domain-Robotics-green)
</p>

## 📌 Overview

A hands-on robotics project exploring **ROS 2 fundamentals and Python-based robot control** through the Turtlesim simulator.

This project focuses on building practical applications using ROS 2 nodes, topics, publishers, subscribers, callbacks, and asynchronous services. It also explores real-time pose monitoring, motion control, and position-based decision-making.

## 🚀 Implemented Projects

### 1. Circular Motion Control
Implemented circular robot movement using ROS 2 publishers and velocity commands.

### 2. Pose Monitoring & Subscription
Developed subscriber nodes to receive real-time turtle position and orientation data using `Pose` messages and callback functions.

### 3. Intelligent Movement Controller
Implemented position-aware movement control with boundary detection using linear and angular velocity commands.

### 4. Service-Based Pen Control
Used ROS 2 service clients to dynamically modify pen colors and drawing properties through asynchronous service requests, Futures, and callbacks.

### 5. Four-Quadrant Color Control
Developed a coordinate-based control system that identifies the turtle's position across four quadrants and dynamically changes pen colors.

| Quadrant | Pen Color |
|---|---|
| Top-Right | 🔴 Red |
| Top-Left | 🟢 Green |
| Bottom-Left | 🔵 Blue |
| Bottom-Right | ⚪ Grey |

## 📸 Project Demonstrations

### Circular Motion
![Circular Motion](screenshots/draw-circle.png)

<img width="1912" height="1046" alt="image" src="https://github.com/user-attachments/assets/e84fea19-fc42-4f33-8375-fd3469eacd59" />

<img width="1833" height="633" alt="Screenshot from 2026-12-29 04-44-28" src="https://github.com/user-attachments/assets/7476153e-a396-4598-8f4e-504612a055ac" />

<img width="1114" height="943" alt="Screenshot from 2026-12-29 04-42-05" src="https://github.com/user-attachments/assets/8264803e-dadc-4734-85c3-72eb523fef10" />

<img width="957" height="1016" alt="Screenshot from 2026-12-28 04-23-11" src="https://github.com/user-attachments/assets/6b8a0f35-f9c8-46d5-ba28-c37ded19abc8" />

### Pose Monitoring
![Pose Subscriber](screenshots/pose-subscriber.png)

### Robot Movement Controller
![Turtle Controller](screenshots/turtle-controller.png)

### Service-Based Pen Control
![Pen Color Control](screenshots/pen-color.png)

### Four-Quadrant Color Control
![Four Quadrant Controller](screenshots/four-quadrants.png)

## 🛠️ Technical Stack

- **Middleware:** ROS 2 Humble
- **Programming Language:** Python 3
- **Simulation:** Turtlesim
- **ROS 2 Client Library:** rclpy
- **Message Packages:** geometry_msgs, turtlesim
- **Environment:** Ubuntu Linux

## 🧠 Key Concepts & Skills

- ROS 2 Nodes and Architecture
- Publisher–Subscriber Communication
- Topics and Message Types
- Callback-Based Programming
- Service Clients and Requests
- Asynchronous Execution and Futures
- Robot Motion Control
- Real-Time Pose Monitoring
- Coordinate Geometry and Conditional Logic

## ⚙️ Setup & Execution

**Prerequisites:** Ubuntu Linux, ROS 2 Humble, Python 3 and Colcon.

**1. Install Turtlesim**
```bash
sudo apt update
sudo apt install ros-humble-turtlesim
```

**2. Build the ROS 2 Workspace**
```bash
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

**3. Launch Turtlesim**
```bash
ros2 run turtlesim turtlesim_node
```

**4. Run an Activity**
```bash
ros2 run my_first_robot_controller <executable_name>
```

Replace `<executable_name>` with the corresponding executable registered in `setup.py`.

## 🌱 Future Exploration

- ROS 2 Custom Messages and Services
- TF2 and Coordinate Transformations
- URDF and Robot Modeling
- Gazebo Simulation
- Sensor Integration and Computer Vision
- Autonomous Robot Navigation

## 👨‍💻 About

I am a Computer Science graduate with an interest in Artificial Intelligence, Machine Learning, and Robotics. This repository represents my practical learning journey toward developing intelligent robotic systems using ROS 2 and Python.

**Learning through implementation, experimentation, and continuous improvement.**

---

<p align="center">
  ⭐ Feel free to explore the projects and follow my robotics learning journey!
</p>
