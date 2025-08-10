import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

@st.cache_resource
def load_model():
    model_path = "best_fish_classifier.h5"  # replace with your model path
    model = tf.keras.models.load_model(model_path)
    return model

model = load_model()

CLASS_NAMES = [
    "Black Sea Sprat", "Gilt-Head Bream", "Hourse Mackerel", "Red Mullet",
    "Red Sea Bream", "Sea Bass", "Shrimp", "Striped Red Mullet",
    "Trout", "Yellowfin Tuna", "Other"
]

def preprocess_image(image: Image.Image, target_size=(224, 224)):
    image = image.convert("RGB")
    image = image.resize(target_size)
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

st.title("🐟 Fish Classifier")
st.write("Upload a fish image to predict its category.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    st.write("🔍 Classifying...")
    img_array = preprocess_image(image)

    predictions = model.predict(img_array)
    confidence_scores = predictions[0]

    predicted_class_idx = np.argmax(confidence_scores)
    predicted_class = CLASS_NAMES[predicted_class_idx]
    predicted_confidence = confidence_scores[predicted_class_idx] * 100

    st.markdown(f"### 🐠 Predicted: **{predicted_class}**")
    st.markdown(f"Confidence: **{predicted_confidence:.2f}%**")

    st.subheader("Confidence Scores by Class:")
    for cls, score in zip(CLASS_NAMES, confidence_scores):
        st.write(f"{cls}: {score*100:.2f}%")
