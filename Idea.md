# 1. Problem Statement

Communication between deaf or mute individuals and people unfamiliar with sign language is often limited due to the lack of real-time translation tools. While sign language is a complete and expressive language system, most individuals do not understand it, creating communication barriers in daily life.

The objective of this project is to design and implement a **computer vision–based Sign Language Translator** that recognizes static hand gestures representing American Sign Language (ASL) alphabets (A–Z) and selected commonly used words (e.g., hello, sorry, help, bye) and converts them into readable text in real time using a webcam and deep learning techniques.

This project focuses on building a scalable, modular, and software-engineered system that can later be extended to dynamic gesture recognition.

---

# 2. Inputs

The system will accept the following inputs:

### Primary Input

* Live video stream from a webcam
* Individual image frames extracted from the video

### Processed Inputs

* Cropped hand region from frame
* Resized and normalized image tensor (e.g., 64x64 or 128x128 pixels)
* Preprocessed image suitable for CNN model inference

### Configuration Inputs

* Model configuration file (`static_config.yaml`)
* Pre-trained model weights
* Class label mapping file

---

# 3. Outputs

The system will produce the following outputs:

### Primary Output

* Predicted alphabet letter (A–Z)
* Predicted commonly used word (e.g., hello, thanks)

### Display Output

* Real-time text display on application window
* Optional probability/confidence score

### Stored Output

* Saved trained model file
* Training logs
* Evaluation metrics (accuracy, confusion matrix)

---

# 4. Core Features

## Functional Features

### 1. Real-Time Webcam Capture

* Capture live video feed
* Extract frames for processing

### 2. Hand Detection & Preprocessing

* Detect hand region in frame
* Resize image
* Normalize pixel values
* Prepare tensor for model inference

### 3. Static Gesture Recognition Engine

* CNN-based classification model
* Recognizes:
  * A–Z alphabets
  * Selected common words

### 4. Prediction Pipeline Controller

* Manages flow:
  * Input → Preprocessing → Model → Output
* Modular design for scalability

### 5. Model Training Module

* Train CNN model on labeled dataset
* Save trained model
* Evaluate performance

### 6. Evaluation Module

* Accuracy calculation
* Confusion matrix generation
* Loss and accuracy curve plotting

### 7. Configuration-Driven Execution

* Use YAML config files for:
  * Image size
  * Batch size
  * Learning rate
  * Model parameters

---

## Software Engineering Features

* Modular folder structure
* Layered architecture
* Separation of concerns
* Logging system
* Unit test structure
* Version control ready
* Extensible to Level-2 (Dynamic Recognition)

---

# 5. Non-Goals (System Limitations)

The system will NOT:

1. Recognize dynamic gestures or sentence-level sign language (this is reserved for Level-2).
2. Perform full sign language grammar translation.
3. Provide multilingual translation.
4. Detect multiple people simultaneously.
5. Work reliably under extreme lighting conditions.
6. Recognize gestures outside the trained dataset.
7. Guarantee medical or accessibility certification compliance.
8. Provide speech-to-sign translation (reverse translation).
9. Replace professional human interpreters.

---

# Clear Scope Summary

This project focuses strictly on:

> Real-time recognition of static ASL alphabet gestures and selected common words using deep learning, designed with modular software engineering principles for future scalability.
