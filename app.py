from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Load trained CNN model
model = tf.keras.models.load_model("mnist_cnn_model.keras")

logging.info("MNIST CNN model loaded successfully")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Handwritten Digit Recognition API",
        "status": "running"
    })


@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Check if an image was uploaded
        if "image" not in request.files:
            return jsonify({
                "success": False,
                "error": "No image provided. Use the 'image' field."
            }), 400

        file = request.files["image"]

        # Check filename
        if file.filename == "":
            return jsonify({
                "success": False,
                "error": "No image selected."
            }), 400

        # Open image
        image = Image.open(io.BytesIO(file.read()))

        # Convert to grayscale
        image = image.convert("L")

        # Resize to MNIST dimensions
        image = image.resize((28, 28))

        # Convert to NumPy array
        image_array = np.array(image)

        # Normalize pixel values
        image_array = image_array.astype("float32") / 255.0

        # Reshape for CNN
        image_array = image_array.reshape(1, 28, 28, 1)

        # Make prediction
        prediction = model.predict(
            image_array,
            verbose=0
        )

        predicted_digit = int(np.argmax(prediction))
        confidence = float(np.max(prediction) * 100)

        # Log prediction
        logging.info(
            f"Prediction request - "
            f"Digit: {predicted_digit}, "
            f"Confidence: {confidence:.2f}%"
        )

        return jsonify({
            "success": True,
            "predicted_digit": predicted_digit,
            "confidence": round(confidence, 2)
        })

    except Exception as e:

        logging.error(f"Prediction error: {str(e)}")

        return jsonify({
            "success": False,
            "error": "Invalid image or prediction failed."
        }), 400


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )