# AI Health Monitor

## Overview
AI Health Monitor is a real-time offline health monitoring system built using Artificial Intelligence, Computer Vision, and Audio Signal Processing. The system detects fatigue, dehydration, hunger, and cough using webcam and microphone input and provides real-time alerts and wellness guidance.

This system helps users maintain physical and mental health by monitoring behavioral patterns and generating daily wellness reports.

---

## Features

• Fatigue Detection using Eye Aspect Ratio (MediaPipe Face Mesh)  
• Dehydration Detection based on time intervals  
• Hunger Detection based on behavioral timing  
• Cough Detection using real-time microphone audio analysis  
• Real-time health alerts with sound notification  
• Background monitoring system  
• Daily wellness report generation (PDF)  
• Fully offline system (no internet required)  
• Privacy-focused design  

---

## Technologies Used

Programming Language:
Python 3.11

Libraries:
OpenCV  
MediaPipe  
NumPy  
SoundDevice  
ReportLab  
Plyer  

Concepts Used:
Computer Vision  
Machine Learning Concepts  
Audio Signal Processing  
Real-time Monitoring Systems  

---

## Project Structure

AI-Health-Monitor/
│
├── src/
│   ├── main_health_monitor.py
│   ├── fatigue_detector.py
│   ├── hydration_logic.py
│   ├── cough_detection.py
│   ├── medicine_guidance.py
│   ├── daily_analysis.py
│   └── daily_report_generator.py
│
├── incident_logs/
├── daily_reports/
├── requirements.txt
└── README.md

---

## How to Run the Project

Step 1: Open Command Prompt

Step 2: Navigate to project folder
cd Desktop\AI-Health-Monitor

Step 3: Activate virtual environment (if using venv)
venv\Scripts\activate

Step 4: Run the main program
cd src
python main_health_monitor.py

---

## How it Works

Fatigue Detection:
Uses MediaPipe Face Mesh to track eye landmarks and calculate Eye Aspect Ratio.

Dehydration Detection:
Tracks time since last hydration and alerts user.

Hunger Detection:
Monitors elapsed time since last food intake.

Cough Detection:
Uses microphone input and audio amplitude analysis.

Report Generation:
Analyzes logged events and generates daily wellness report.

---

## Advantages

• Fully offline system  
• Real-time monitoring  
• Privacy-safe  
• Lightweight and fast  
• Helps improve user health awareness  

---

## Future Improvements

• Mobile application integration  
• Cloud report storage  
• Heart rate monitoring  
• Emotion detection  
• Smart wearable integration  

---

## Author

Ranjith M  
B.E Artificial Intelligence  
AI Health Monitor Project  

---

## GitHub Repository

https://github.com/Ranjith-M-11/AI-Health-Monitor
