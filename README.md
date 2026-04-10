# 🛡️ AI Guardian — Enterprise AI Surveillance & Threat Intelligence System

## 🎥 Live System Demo (Watch First)

🚀 Real-world working demonstration:  
👉 https://drive.google.com/file/d/1PGt-Hj29uG8P7mSWQKRVQpPO8m5Kgz0B/view?usp=sharing

---

# 🚨 Problem Definition

Traditional CCTV systems are **passive monitoring tools**.

They:

- Only record footage 📹  
- Require constant human monitoring 👨‍✈️  
- Cannot detect threats in real-time ❌  
- Cannot differentiate between authorized and unauthorized people  
- Generate no actionable intelligence  

👉 Result:  
Security teams react **after incidents occur**, not before.

---

# 💡 Solution — AI Guardian

**AI Guardian** is a **real-time AI-powered surveillance system** that transforms cameras into **intelligent security decision systems**.

It can:

✔ Detect people  
✔ Track individuals  
✔ Recognize identities  
✔ Detect weapons  
✔ Analyze behavior  
✔ Make decisions  
✔ Trigger alerts automatically  

---

# 🧠 Core Innovation — Smart Security Intelligence

## 🔫 Context-Aware Weapon Detection (Key Feature)

This system intelligently understands:

> “WHO is holding the weapon?”

---

## 🎯 Real-World Logic

| Scenario | System Behavior |
|----------|----------------|
| 👮 Security Guard with weapon | ✅ No Alert |
| 🧍 Unknown person | ⚠️ Monitor |
| 🚨 Unknown person with weapon | 🚨 **Immediate Alert** |

---

## 👮 Security Guards Handling (VERY IMPORTANT)

### 📂 Where to Store Guard Images?

Store images of authorized persons (e.g., guards) in:

```
Face_recogination_images/
```

---

### 🧠 What Happens Internally?

- System loads all images from this folder  
- Converts them into **face encodings**  

During runtime:

- Matches detected faces with stored data  
- Identifies person as **Known or Unknown**

---

### 🎯 Final Decision Logic

- Known Person + Weapon → ❌ Ignore  
- Unknown Person + Weapon → 🚨 Alert  

---

### 💼 Why This Matters

✔ Prevents false alarms  
✔ Works in real environments (banks, offices, factories)  
✔ Makes system **production-ready**  

---

# 🧍 Loitering Detection (Behavior Analysis)

## 📌 What is Loitering?

Loitering = A person staying in one place **longer than expected**

---

## ⚙️ How It Works

- Each tracked person has a **timer**  
- System tracks how long they stay  

If time exceeds threshold (default: 30 sec):

👉 🚨 Alert is triggered  

---

## 🎯 Use Cases

- Suspicious person near restricted area  
- Someone waiting too long (possible threat)  
- Pre-crime detection  

---

# 🏗️ System Architecture

```
Camera Stream
   ↓
Image Processing (Gamma + CLAHE)
   ↓
YOLOv8 Detection
   ↓
DeepSORT Tracking
   ↓
Face Recognition
   ↓
Weapon Detection
   ↓
Loitering Detection
   ↓
Decision Engine
   ↓
🚨 Alert System
   ↓
📸 Image Capture
   ↓
📹 Video Recording
   ↓
🗂️ Event Storage
   ↓
🌐 Dashboard Display
```

---

# ⚙️ Module-Level Breakdown

## 🔍 Detection (detection.py)
- YOLOv8-based person detection  
- Filters only target class: `person`  

---

## 🎯 Tracking (tracking.py)
- DeepSORT tracking  
- Assigns unique ID to each person  

---

## 👤 Face Recognition (face_recognition_module.py)

Loads images from:

```
Face_recogination_images/
```

- Encodes faces  
- Matches in real-time  

---

## 🔫 Weapon Detection (weapon_detection.py)
- Custom YOLO model  
- Detects weapons like guns/knives  

---

## 🧠 Weapon Logic (weapons.py)
- Checks overlap between:
  - Weapon  
  - Person  
  - Face position  
- Ensures accurate detection  

---

## 🧍 Loitering (loitering.py)
- Tracks time per person  
- Triggers alert after threshold  

---

## 📧 Alert System (email_alert.py)

### 🚨 Automatically:

✔ Captures image  
✔ Records video  
✔ Sends email  
✔ Logs event  

---

## 📹 Recording System (video_recording.py)
- Maintains frame buffer (before event)  
- Records after detection  
- Saves video evidence  

---

## 🗂️ Event Manager (event_manager.py)

### 📌 Automatically Stores:
- Event type  
- Person ID  
- Image path  
- Video path  
- Timestamp  

👉 Used in dashboard for history view  

---

# 🌐 Secure Web Dashboard

## 🔐 Features:
- Admin login authentication  
- Session-based access control  
- Unauthorized users redirected to login  

---

## 📊 Dashboard Capabilities:

✔ Live camera streaming  
✔ Start/Stop control  
✔ Alerts page  
✔ Event history with:
- Images  
- Videos  
- Time  

👉 This makes the system **fully controlled & secure**

---

# 🔄 Automatic Workflow

### Without Human Intervention:

✔ Detects threats  
✔ Decides intelligently  
✔ Captures evidence  
✔ Sends alerts  
✔ Stores events  
✔ Displays on dashboard  

---

# ⚡ Setup Guide

## 1️⃣ Clone Repo

```bash
git clone https://github.com/Abdullah-1-11/AI-Guardian-Intelligent-Surveillance-System.git
cd AI-Guardian-Intelligent-Surveillance-System
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📧 Email Setup (Important)

### File:
```
Backend/Alerts/email_alert.py
```

### Replace:

```python
self.sender_email = "your_email@gmail.com"
self.password = "your_16_digit_app_password"
self.reciever_email = "receiver_email@gmail.com"
```

---

## 🔐 Steps:

1. Enable Gmail 2-Step Verification  
2. Generate App Password  
3. Paste into code  

---

# ▶️ Run Project

```bash
uvicorn Backend.main:app --reload
```

---

# 🌐 Access

```
http://127.0.0.1:8000
```

---

# 🔐 Login

```
Username: admin
Password: 1234
```

---

# 📂 Full Project Structure

```text
AI_Guardian/
│
├── Backend/
│   │
│   ├── main.py
│   │
│   ├── Ai/
│   │   │
│   │   ├── detection.py
│   │   ├── face_recognition_module.py
│   │   ├── tracking.py
│   │   └── weapon_detection.py
│   │
│   ├── Alerts/
│   │   └── email_alert.py
│   │
│   ├── Camera/
│   │   └── camera_stream.py
│   │
│   ├── Event_Manager/
│   │   └── event_manager.py
│   │
│   ├── Security/
│   │   ├── loitering.py
│   │   └── weapons.py
│   │
│   ├── Service/
│   │   ├── video_service.py
│   │   └── video_recording.py   
│   │
│   └── Utils/
│       └── image_processing.py
│
├── Frontend/
│   ├── Static/
│   │   ├── alerts_script.js
│   │   ├── home_script.js
│   │   ├── alerts_style.css
│   │   ├── home_style.css
│   │   └── login_style.css
│   │
│   └── Templates/
│       ├── alerts.html
│       ├── home.html
│       └── login.html
│
├── Models/
│   ├── weapon.pt
│   └── yolov8n.pt
│
├── Events/
│   ├── Images/
│   └── Videos/
│
├── Face_recogination_images/
│
├── README.md
└── requirements.txt
```


# 🔮 Future Enhancements

- WhatsApp Alerts Integration 📱  
- Telegram Bot Alerts 🤖  
- Cloud Storage (AWS / Firebase)  
- Multi-camera system  
- Mobile App  

---

# 💼 Why This Project is Valuable

✔ Real-world problem solving  
✔ AI + Backend + Frontend integration  
✔ Smart decision-making system  
✔ Production-ready architecture  

---
# 💼 For Recruiters & Clients

This project demonstrates:

✔ Advanced Computer Vision  
✔ Real-time system design  
✔ Intelligent decision systems  
✔ Full-stack engineering  

📩 Available for:

- Freelance Projects  
- Remote Jobs  
- AI / Machine Learning Engineer  
- Computer Vision Engineer  
- Security AI Engineer

---

## 👨‍💻 Author
**Abdullah**  
📧 00111abdullah00111@gmail.com  
🌍 Pakistan 🇵🇰  

---

# 🛡️ AI Guardian — From Surveillance to Intelligent Security
