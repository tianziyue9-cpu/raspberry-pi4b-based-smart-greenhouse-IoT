# Smart Greenhouse System

## Overview

A Raspberry Pi-based smart greenhouse project integrating environmental sensing, feedback control, computer vision, and embedded software development.

The project aims to develop a modular cyber-physical system capable of autonomous environmental control, intelligent access control, and future cloud-based monitoring through AWS IoT.

## Features

### Environmental Monitoring

- Temperature and humidity sensing using DHT22
- Ambient light measurement using BH1750

### Automatic Control

- Hysteresis-based temperature control
- Proportional light control
- GPIO-based fan control
- PWM-based grow light control

### Intelligent Access Control

- Servo-based gate control
- Non-blocking automatic gate closure
- IMX519 camera integration module
- YuNet face detection
- SFace facial feature matching

### Software Architecture

- Modular Python packages
- Separation of sensor drivers, actuator drivers, and control algorithms
- Periodic task scheduling utilities
- Temperature control simulation

## Hardware

| Component       | Purpose                           |
| --------------- | --------------------------------- |
| Raspberry Pi 4B | Edge computing and system control |
| DHT22           | Temperature and humidity sensing  |
| BH1750          | Ambient light sensing             |
| IMX519          | Image acquisition                 |
| DC Fan          | Ventilation                       |
| PWM Grow Light  | Supplemental lighting             |
| Servo Motor     | Model gate control                |
| LEDs            | System status indication          |

## Control Algorithms

- Hysteresis Control
- Proportional Control
- Non-blocking Time-based Control

## Simulation

The temperature control algorithm can be tested independently without Raspberry Pi hardware:

```bash
python3 simulation.py
```

## Development Status

The initial sensor, actuator, controller, and computer vision modules have been developed. Basic environmental control algorithms have been tested in software.

Full hardware integration, camera-based access control integration, and actuator calibration are pending.

The facial recognition module is intended for educational demonstration and does not implement production-grade access security or liveness detection.

## Roadmap

- [x] Modular software architecture
- [x] Sensor driver development
- [x] Actuator driver development
- [x] Hysteresis control simulation
- [x] Proportional light control
- [x] Non-blocking gate control module
- [x] Computer vision module development
- [ ] Multithreaded control architecture
- [ ] Multiprocess vision processing
- [ ] Shared system state and fault management
- [ ] Flask-based web dashboard
- [ ] AWS IoT Core and MQTT integration
- [ ] AWS IoT Device Shadow
- [ ] DynamoDB historical data storage
- [ ] Complete hardware validation

## Technologies

Python, Raspberry Pi, Linux, GPIO, I2C, PWM, OpenCV, ONNX, Feedback Control.

Planned technologies: Flask, MQTT, AWS IoT Core, DynamoDB.

## Third-Party Models

Face detection and facial recognition are based on the pretrained YuNet and SFace models provided by OpenCV Zoo.

Personal facial images and device credentials are excluded from the repository.
