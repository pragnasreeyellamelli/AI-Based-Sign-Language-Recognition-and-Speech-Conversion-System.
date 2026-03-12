**AI-Based Sign Language Recognition and Speech Conversion System
Overview**

🤖This project is an AI-based system that recognizes hand gestures of sign language using computer vision and converts them into text and speech in real time. The system helps bridge the communication gap between deaf or mute individuals and people who do not understand sign language.

**Features**

Real-time hand gesture detection

Sign language recognition using AI

Converts gestures into text output

Text-to-speech conversion for audio output

User-friendly interface

**Technologies Used**

Python

OpenCV

MediaPipe

NumPy

pyttsx3 (Text-to-Speech)

Streamlit (for interface)

**How It Works**

The webcam captures hand gestures.

MediaPipe detects hand landmarks.

The system processes the gesture using predefined logic or trained models.

The recognized sign is converted into text.

The text is then converted into speech using a text-to-speech engine.

**Installation**

Clone the repository

git clone https://github.com/your-username/sign-language-recognition.git

Navigate to the project folder

cd sign-language-recognition

Install required libraries

pip install opencv-python mediapipe pyttsx3 numpy streamlit
Run the Project
streamlit run sign_language.py
Applications

Assisting deaf and mute individuals

Educational tools for learning sign language

Human-computer interaction systems

Accessibility technology

**Future Enhancements**

Support for more sign language gestures

Deep learning model for higher accuracy

Mobile application integration

Multilingual speech output

**Author**

Pragnasree Yellamelli
