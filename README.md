# 🚗 Smart Driver Authorization and Age Based Speed Control System

> Real-time AI-powered driver monitoring system that automatically locks/unlocks vehicle engine based on driver presence detection — built for Indian roads.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.13-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎯 Problem Statement

Every year **1.68 lakh people die** on Indian roads. Key causes:
- Unauthorized and underage drivers operating vehicles freely
- No real-time driver verification at vehicle level
- No automated speed control based on driver age
- License fraud goes completely undetected

## 💡 Solution

Smart Driver Authorization and Age Based Speed Control System is a **3-layer defence system** for Indian roads:

### ✅ Layer 1 — Driver Presence Detection (Built)
- Camera monitors driver seat in real-time
- Engine runs only when driver is present
- 5 second countdown before engine locks
- Instant unlock when driver returns

### 🔜 Layer 2 — Identity Verification (Coming Soon)
- Face recognition — only authorized drivers can start vehicle
- Unknown face triggers immediate lock + alert
- Prevents unauthorized and underage driving

### 🔜 Layer 3 — Age Based Speed Control (Coming Soon)
- Estimates driver age using AI
- Automatically sets speed limits:
  - Under 22 years → 60 kmph max
  - 22 to 29 years → 80 kmph max
  - 30 and above → Full speed

---

## 🔧 Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.14 |
| Computer Vision | OpenCV 4.13 |
| Face Detection | Haar Cascade Classifier |
| Face Recognition | DeepFace (Stage 2) |
| Age Estimation | DeepFace (Stage 3) |
| Hardware Planned | Raspberry Pi 4B |
| Camera | Pi Camera Module / Webcam |
| API Integration | VAHAN + DigiLocker (Stage 4) |

---

## ⚙️ How Current Version Works

Driver sits in vehicle

↓

Camera detects face in real-time

↓

ENGINE: RUNNING ✅

↓

Driver leaves seat

↓

DRIVER MISSING! Locking in 5s...

↓

ENGINE: LOCKED 🔴

↓

Driver returns

↓

ENGINE: RUNNING ✅

---

## 🚀 How To Run

**1. Clone the repository**
```bash
git clone https://github.com/HarshithLakavath/Smart-Driver-Authorization-and-Age-Based-Speed-Control-System.git
```

**2. Install dependencies**
```bash
pip install opencv-python
```

**3. Run**
```bash
python smartdrive.py
```

**4. Controls**
- System starts automatically
- Press **Q** to quit

---

## 🗺️ Roadmap

- [x] Stage 1 — Face detection + Engine lock/unlock ✅
- [x] Stage 2 — Face recognition — authorized drivers only ✅
- [ ] Stage 3 — Age estimation + Speed tier control
- [ ] Stage 4 — Raspberry Pi physical prototype
- [ ] Stage 5 — VAHAN API + DigiLocker integration
- [ ] Stage 6 — Mobile app dashboard

---

## 📊 Why This Matters

| Statistic | Source |
|---|---|
| 1.68 lakh deaths annually on Indian roads | MoRTH 2023 |
| 84% accidents due to driver negligence | MoRTH |
| 53% fatal crashes involve drivers under 25 | NCRB 2023 |
| 4.5 crore+ vehicles lack smart safety systems | VAHAN |

---

## 🌍 Vision

**Phase 1** — India (Validate + prove product works)  
**Phase 2** — Southeast Asia (Scale to similar markets)  
**Phase 3** — Middle East and Africa (High theft markets)  
**Phase 4** — Europe and USA (OEM integration)  

---

## 👨‍💻 Team

**SmartDrive Innovators**  
- Harshith Lakavath — Team Lead  
- CVR College of Engineering, Telangana, India  

---

## 📌 Competition

Built for national-level road safety and smart mobility hackathons across India including IIT Madras Road Safety Hackathon and Smart India Hackathon 2026.

---

> *"84% of road crashes are due to driver negligence — Smart Driver Authorization and Age Based Speed Control System eliminates it."*
