## 📋 Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Operations Guide](#operations-guide)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Technologies Used](#technologies-used)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

The **Smart Classroom Student Counting System** is an automated attendance and classroom monitoring solution that leverages artificial intelligence and computer vision to detect and count students in real-time. The system uses a camera feed (compatible with Raspberry Pi) to capture classroom video, processes frames using the YOLOv8 object detection model, and provides real-time analytics through an intuitive web dashboard.

This solution eliminates manual attendance taking, reduces human error, and provides valuable insights into classroom occupancy patterns.

---

## 📘 Problem Statement

### Current Challenges

Educational institutions face several challenges with traditional attendance systems:

1. **Manual Counting**: Time-consuming and prone to human error
2. **Inefficiency**: Teachers spend valuable class time on attendance
3. **Inaccurate Records**: Difficult to maintain accurate historical data
4. **Limited Analytics**: No insights into classroom occupancy patterns
5. **Real-time Monitoring**: Inability to monitor classroom occupancy remotely

### Our Solution

This project provides an automated system that:

- ✅ Detects students from live camera feed
- ✅ Counts students present in real-time
- ✅ Maintains accurate attendance records automatically
- ✅ Provides analytics dashboard for monitoring
- ✅ Works on edge devices like Raspberry Pi
- ✅ Stores historical data for analysis

---

## ✨ Features

### Core Features

- 🎥 **Real-time Detection**: Detect and count students using YOLOv8
- 📊 **Live Dashboard**: Web-based dashboard with real-time analytics
- 💾 **Data Persistence**: Store attendance in SQLite database and CSV
- ⏰ **Hourly Tracking**: Automatic attendance snapshots every 1 hour
- 📈 **Analytics**: View trends, averages, and attendance patterns
- 🔔 **Automatic Logging**: Save attendance data at configurable intervals
- 🖥️ **Computer Vision**: Bounding box visualization and confidence display
- 📱 **Responsive UI**: Modern, intuitive Streamlit dashboard

### Advanced Features

- 🎯 **Configurable Settings**: Customize detection parameters
- 🔍 **Noise Filtering**: Filter out small false detections
- 📉 **Historical Analysis**: View past attendance records
- 📥 **Data Export**: Download attendance data as CSV
- 🔄 **Auto-refresh**: Real-time dashboard updates
- 📊 **Statistical Insights**: Min, max, and average attendance

---

## 🏗️ System Architecture

```
┌─────────────────┐
│  Camera Feed    │
│ (Raspberry Pi)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  YOLOv8 Model   │
│ Person Detection│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Student Counter │
│  & Tracker      │
└────────┬────────┘
         │
         ├──────────────┐
         │              │
         ▼              ▼
┌──────────────┐  ┌──────────────┐
│   Database   │  │   CSV File   │
│   (SQLite)   │  │   Storage    │
└──────────────┘  └──────────────┘
         │
         ▼
┌─────────────────┐
│   Streamlit     │
│   Dashboard     │
└─────────────────┘
```

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Webcam or Raspberry Pi Camera Module
- 4GB RAM (minimum)

### Step 1: Open the Project Folder

```bash
cd /home/pavan/Desktop/smart-classroom-ai
```

### Step 2: Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Optional Test Data Setup

If you want dashboard data before running live detection:

```bash
python utils/populate_db.py
```

### One-Command Setup (Alternative)

```bash
chmod +x setup.sh
./setup.sh
```

---

## 💻 Usage

### Activate Environment First

Run this in every new terminal before project commands:

```bash
cd /home/pavan/Desktop/smart-classroom-ai
source venv/bin/activate
```

### Main Run Commands

Start interactive launcher:

```bash
python run_app.py
```

Start full live system (detection + live dashboard):

```bash
python run_live_system.py
```

Start detection only:

```bash
python -m app.main
```

Start live dashboard only:

```bash
streamlit run ui/dashboard_live.py
```

Start standard analytics dashboard:

```bash
streamlit run ui/dashboard.py
```

### Shell Script Shortcuts

```bash
chmod +x start.sh
./start.sh live
./start.sh detect
./start.sh dashboard
./start.sh demo
./start.sh stats
```

### Controls

- Detection window: press `q` or `ESC` (depending on mode) to stop
- Dashboard: press `Ctrl+C` in terminal to stop
- Default dashboard URL: `http://localhost:8501`

### Dashboard Features

- 📊 **Real-time Metrics**: Current count, average, max, min
- 📈 **Timeline Chart**: Attendance over time
- 📉 **Distribution Chart**: Frequency distribution
- 📋 **Records Table**: Recent attendance records
- 📥 **Download Data**: Export to CSV
- 🔄 **Auto-refresh**: Toggle automatic updates

---

## 🧭 Operations Guide

### Command Reference

| Command | Purpose |
|---------|---------|
| `python run_app.py` | Interactive menu launcher |
| `python run_live_system.py` | Start detection + live dashboard together |
| `./start.sh live` | Quick full system start |
| `./start.sh detect` | Detection only |
| `./start.sh dashboard` | Dashboard only |
| `./start.sh demo` | Demo mode without camera |
| `./start.sh stats` | View latest attendance statistics |

### Live Connection Flow

Detection and dashboard are connected through the SQLite database:

1. Detection process writes attendance records.
2. Dashboard reads those records and refreshes charts.
3. Live status depends on how recent the last saved record is.

### Hourly Attendance Behavior

- Attendance save interval is hourly (`SAVE_INTERVAL = 3600`).
- Dashboard refresh remains fast (seconds), but new saved points appear hourly.
- Live mode uses a wider freshness threshold to account for hourly saves.

### Time Range Filter

Both dashboards support filtering records by time windows:

- Last 1 Hour
- Last 3 Hours
- Last 6 Hours
- Last 12 Hours
- Last 24 Hours
- All Records

The selected range updates metrics, charts, tables, and CSV export.

### Camera Permission Fix (Linux)

If camera access fails:

```bash
sudo usermod -a -G video $USER
```

Then logout/login and test:

```bash
python -c "import cv2; cap=cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera Not Accessible'); cap.release()"
```

### Quick Troubleshooting

Check running processes:

```bash
ps aux | grep -E "app.main|dashboard_live|live_demo"
```

Check latest database record:

```bash
python -c "import sqlite3; c=sqlite3.connect('database/attendance.db'); cur=c.cursor(); cur.execute('SELECT timestamp, student_count FROM attendance ORDER BY timestamp DESC LIMIT 1'); print(cur.fetchone()); c.close()"
```

---

## 📁 Project Structure

```
smart-classroom-ai/
│
├── app/
│   ├── config.py              # Configuration settings
│   └── main.py                # Main detection application
│
├── data/
│   └── attendance.csv         # CSV attendance records
│
├── database/
│   ├── db.py                  # Database operations
│   └── attendance.db          # SQLite database (created at runtime)
│
├── detection/
│   ├── counter.py             # Student counting logic
│   └── detector.py            # YOLOv8 person detection
│
├── models/
│   └── yolov8n.pt             # YOLOv8 nano model
│
├── training/
│   ├── dataset.yaml           # Training dataset config
│   └── train_model.py         # Model training script
│
├── ui/
│   └── dashboard.py           # Streamlit web dashboard
│
├── utils/
│   ├── camera.py              # Camera initialization
│   ├── helpers.py             # Utility functions
│   └── populate_db.py         # Sample data generator
│
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## ⚙️ Configuration

Edit [`app/config.py`](app/config.py) to customize settings:

### Camera Settings

```python
CAMERA_INDEX = 0              # Camera device index
CAMERA_WIDTH = 640            # Frame width
CAMERA_HEIGHT = 480           # Frame height
CAMERA_FPS = 30               # Frames per second
```

### Detection Settings

```python
CONFIDENCE_THRESHOLD = 0.5    # Detection confidence (0-1)
MIN_DETECTION_SIZE = 50       # Minimum detection size (pixels)
MODEL_DEVICE = "cpu"          # "cpu" or "cuda"
```

### Logging Settings

```python
SAVE_INTERVAL = 60            # Save attendance every N seconds
LOG_DETECTIONS = True         # Print logs to console
```

### Raspberry Pi Optimization

For Raspberry Pi deployment:

```python
CAMERA_WIDTH = 640            # Lower resolution
CAMERA_HEIGHT = 480
MODEL_DEVICE = "cpu"          # Use CPU
SAVE_INTERVAL = 120           # Reduce disk writes
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core programming language |
| **YOLOv8** | Real-time object detection |
| **OpenCV** | Computer vision and video processing |
| **Streamlit** | Web dashboard framework |
| **SQLite** | Database for attendance records |
| **Pandas** | Data manipulation and analysis |
| **Plotly** | Interactive visualizations |
| **Ultralytics** | YOLOv8 implementation |

---

## 📊 Expected Outcomes

The system successfully:

1. ✅ **Detects Students**: Accurately identifies people in classroom environment
2. ✅ **Counts in Real-time**: Provides instant student count updates
3. ✅ **Displays Results**: Shows count and visualizations on screen
4. ✅ **Maintains Records**: Automatically stores attendance data
5. ✅ **Provides Analytics**: Offers insights through dashboard
6. ✅ **Edge Compatible**: Runs on Raspberry Pi for edge deployment

### Sample Output

```
✅ Database initialized: database/attendance.db
✅ Camera started

🎥 Smart Classroom AI - Running
Press ESC to quit

[2026-03-06 09:05:15] Students: 32 | Saved to database
[2026-03-06 09:06:15] Students: 35 | Saved to database
[2026-03-06 09:07:15] Students: 33 | Saved to database

📊 Session Statistics:
   Total Records: 26
   Average Attendance: 28.5
   Max Attendance: 35
   Min Attendance: 0

✅ Application closed successfully
```

---

## 🔮 Future Enhancements

### Planned Features

- [ ] **Face Recognition**: Identify individual students
- [ ] **Attendance Reports**: Generate PDF reports
- [ ] **Email Notifications**: Alert for low attendance
- [ ] **Mobile App**: iOS/Android companion app
- [ ] **Multi-camera Support**: Monitor multiple classrooms
- [ ] **Cloud Integration**: Store data in cloud database
- [ ] **API Endpoints**: RESTful API for integration
- [ ] **Advanced Analytics**: Predictive attendance models
- [ ] **Mask Detection**: COVID-19 safety compliance
- [ ] **Social Distancing**: Monitor classroom spacing

### Optimization

- [ ] Model quantization for faster inference
- [ ] GPU acceleration support
- [ ] Distributed processing for multiple cameras
- [ ] Custom model training for better accuracy

---

## 🎯 Objectives

### Primary Objectives

1. ✅ Develop computer vision model for people detection
2. ✅ Count students present during lectures
3. ✅ Implement on edge devices (Raspberry Pi compatible)
4. ✅ Provide user interface dashboard
5. ✅ Store attendance data for analysis

### Secondary Objectives

- Improve accuracy through model fine-tuning
- Reduce false positives with noise filtering
- Provide comprehensive analytics
- Enable easy deployment and configuration

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👥 Authors

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- YOLOv8 by Ultralytics
- OpenCV community
- Streamlit team
- Educational institutions for inspiration

---

## 📞 Support

For questions or support, please:

- Open an issue on GitHub
- Email: your.email@example.com
- Documentation: [Project Wiki](https://github.com/yourusername/smart-classroom-ai/wiki)

---

## 📊 Project Status

🟢 **Active Development** - Version 1.0.0

**Last Updated**: March 6, 2026

---

Made with ❤️ for smarter classrooms
