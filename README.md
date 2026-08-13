# Handwritten Digit Recognition using CNN and Flask

## 📌 Project Overview

This project is an end-to-end Deep Learning application that recognizes handwritten digits from 0 to 9 using a Convolutional Neural Network (CNN) trained on the MNIST dataset.

The trained CNN model is saved and exposed through a Flask REST API. External applications can send an image to the API and receive the predicted digit and confidence score in JSON format.

---

## 🎯 Objectives

- Load and preprocess the MssNIST dataset
- Build a Convolutional Neural Network
- Train the CNN to recognize handwritten digits
- Evaluate model accuracy
- Save the trained model
- Create a Flask REST API
- Accept image input through an API endpoint
- Return predictions in JSON format
- Handle invalid requests gracefully
- Log prediction requests

---

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- Flask
- NumPy
- Pillow
- OpenCV
- Matplotlib
- Scikit-learn
- Requests

---

## 🧠 CNN Architecture

The model uses the following architecture:

1. Conv2D - 32 filters
2. MaxPooling2D
3. Conv2D - 64 filters
4. MaxPooling2D
5. Flatten
6. Dense - 128 neurons
7. Dropout
8. Dense - 10 output classes

The final layer uses Softmax activation to classify the input into one of the ten digits from 0 to 9.

---

## 📊 Dataset

The project uses the MNIST handwritten digit dataset.

- Training images: 60,000
- Testing images: 10,000
- Image size: 28 × 28 pixels
- Classes: 10
- Classes: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9

---

## 📈 Model Performance

## 📈 Model Performance

The CNN achieved **99.01% test accuracy** on the MNIST test dataset.

| Metric | Result |
|---|---:|
| Test Accuracy | **99.01%** |
| Dataset | MNIST |
| Test Images | 10,000 |
| Classes | 10 (0–9) |

## 🚀 Flask API

The trained model is served through a Flask REST API.

### Home Endpoint

```text
GET /

## 👨‍💻 Author

Prince Gautam
