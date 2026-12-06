# Raspberry Pi 4B Based Smart Greenhouse IoT System

**Version: v0.2.0 — Concurrent Control Architecture**

## Project Overview

This project is a Raspberry Pi 4B-based smart greenhouse system that integrates environmental sensing, feedback control, computer vision, embedded software, and IoT technologies.

The system is designed to automatically monitor environmental conditions, regulate temperature and lighting, manage access through facial recognition, and monitor system health. Its modular architecture provides a foundation for future web-based management and cloud connectivity through AWS IoT.

## Architecture Evolution: v0.1.0 to v0.2.0

Version 0.1.0 established the fundamental software architecture, including independent sensor drivers, actuator drivers, control algorithms, and computer vision modules. Environmental monitoring and control were executed sequentially within a single main loop.

Version 0.2.0 introduces a hybrid concurrency architecture combining multithreading and multiprocessing. Instead of executing different control functions sequentially, the system distributes them across independent execution units.

| Component | v0.1.0 | v0.2.0 |
|---|---|---|
| Execution Architecture | Single-threaded | Multithreading and multiprocessing |
| Temperature Control | Sequential execution | Independent thread |
| Light Control | Sequential execution | Independent thread |
| Gate Control | Standalone module | Independent thread |
| Computer Vision | Standalone module | Independent process |
| Data Management | Local variables | Thread-safe shared state |
| Task Communication | Direct function calls | Shared state and IPC Queue |
| Fault Monitoring | Basic exception handling | Timeout and liveness detection |
| System Shutdown | Basic resource cleanup | Coordinated task shutdown |

## Concurrent System Architecture

```
Main Process
│
├── Temperature Control Thread
│   ├── DHT22
│   ├── Hysteresis Controller
│   └── Cooling Fan
│
├── Light Control Thread
│   ├── BH1750
│   ├── Proportional Controller
│   └── PWM Grow Light
│
├── Gate Control Thread
│   ├── Command Queue
│   └── Servo Motor
│
├── System Status Thread
│   ├── Sensor Timeout Detection
│   └── Status LEDs
│
└── Shared System State
    └── Threading Lock

Independent Vision Process
│
├── IMX519 Camera
├── YuNet Face Detection
├── SFace Facial Recognition
└── Authorization Events
          │
          └── IPC Queue → Gate Control Thread
```

## Design Rationale

### Multithreaded Environmental Control

Temperature monitoring, light regulation, gate control, and system health monitoring have different execution frequencies and timing requirements.

A sequential execution architecture introduces unnecessary dependencies between these tasks. A slow sensor operation or delayed task may affect the execution timing of other control functions.

Version 0.2.0 assigns each control function to an independent thread, allowing tasks to operate concurrently at their own execution intervals.

| Thread | Function | Configured Waiting Interval |
|---|---|---|
| Temperature Thread | Temperature monitoring and fan control | 2.5 s |
| Light Thread | Light monitoring and PWM regulation | 1.0 s |
| Gate Thread | Command processing and gate control | 0.1 s |
| Status Thread | System health monitoring | 1.0 s |

This architecture improves task independence, system responsiveness, maintainability, and scalability.

### Independent Computer Vision Process

Camera acquisition, face detection, and facial feature matching involve more computationally intensive operations than environmental sensing and GPIO control.

Running computer vision within the main control loop could introduce variable processing delays and interfere with environmental control tasks.

Therefore, the computer vision subsystem operates in a separate process with its own Python interpreter, memory space, camera resources, and recognition models.

The multiprocessing architecture provides several advantages:

- Allows vision processing and environmental control to execute independently.
- Enables better utilization of the Raspberry Pi's multicore processor.
- Avoids sharing a single Python Global Interpreter Lock between vision and control processes.
- Reduces direct timing dependencies between computationally intensive vision operations and environmental control tasks.
- Provides a clearer boundary for process supervision and future subsystem expansion.

The vision process communicates authorization events to the gate control thread through a multiprocessing Queue instead of directly controlling hardware.

### Shared State and Thread Synchronization

A centralized `SystemState` class manages environmental measurements, actuator commands, gate status, and system health information.

A threading Lock protects shared data during read and write operations, preventing inconsistent snapshots caused by concurrent access.

This centralized data interface also provides a foundation for future REST APIs, web dashboards, and cloud-based monitoring.

### System Lifecycle and Fault Monitoring

The main process manages the initialization, execution, supervision, and shutdown of all threads and processes.

The system incorporates:

- Sensor data timestamp tracking
- Sensor timeout detection
- Thread and process liveness monitoring
- Event-based cooperative shutdown
- Hardware resource cleanup

## Control Algorithms

| Control Algorithm | Application |
|---|---|
| Hysteresis Control | Temperature regulation |
| Proportional Control | Supplemental lighting |
| Non-blocking Time-based Control | Automatic gate closure |
| Timeout Detection | System health monitoring |

## Hardware Components

| Component | Function |
|---|---|
| Raspberry Pi 4B | Main computing platform |
| DHT22 | Temperature and humidity measurement |
| BH1750 | Ambient light measurement |
| IMX519 Camera | Image acquisition |
| DC Fan | Temperature regulation |
| PWM Grow Light | Supplemental lighting |
| Servo Motor | Automated gate control |
| Red and Green LEDs | System status indication |

## Project Structure

```
smart_greenhouse/
├── main.py
├── simulation.py
├── simulation_v2.py
├── requirements.txt
├── sensors/
├── actuators/
├── controllers/
├── core/
├── tasks/
├── vision/
├── models/
└── tests/
```

## Simulation and Testing

The project includes hardware-independent simulation programs for evaluating control algorithms, concurrent execution, inter-process communication, and system behavior.

Temperature control simulation:

```bash
python3 simulation.py
```

Concurrent system simulation:

```bash
python3 simulation_v2.py
```

Sensor timeout and recovery testing:

```bash
python3 -m tests.test_timeout
```

The concurrent software architecture has been implemented, and initial hardware-independent simulation and sensor timeout testing have been performed. Full hardware integration, camera-based recognition testing, actuator calibration, and system reliability validation remain in progress.

## Technologies

- Python
- Raspberry Pi
- Linux
- GPIO, I2C and PWM
- Multithreading
- Multiprocessing
- Inter-process Communication (IPC)
- Thread Synchronization
- Feedback Control
- OpenCV
- ONNX
- YuNet and SFace

## Development Roadmap

- [x] v0.1.0 — Modular Control Foundation
- [x] v0.2.0 — Concurrent Control Architecture
- [ ] v0.3.0 — Flask Web Dashboard and REST API
- [ ] v0.4.0 — AWS IoT Cloud Integration
- [ ] v0.5.0 — Hardware Integration and Reliability Testing
- [ ] v1.0.0 — Complete Smart Greenhouse IoT System

## Third-Party Models

The computer vision subsystem uses pretrained YuNet and SFace models provided by OpenCV Zoo.

Model files, personal facial images, and device credentials are excluded from the repository.