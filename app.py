import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np

# Load model
model = tf.keras.models.load_model(
    'model/pneumonia_model.h5'
)

# Title
st.title("Medical Image Classification")
st.write("Pneumonia Detection from Chest X-Ray")

# Upload image
uploaded_file = st.file_uploader(
    "Upload X-ray Image",
    type=["jpg", "png", "jpeg"]
)

# Prediction function
def predict_image(image):

    img = image.resize((150,150))
    img_array = np.array(img)/255.0

    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    return prediction

# Predict
if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Image",
            use_column_width=True
        )

        prediction = predict_image(image)

        if prediction[0][0] > 0.5:
            st.error("Prediction: PNEUMONIA")
        else:
            st.success("Prediction: NORMAL")

    except Exception as e:
        st.error("Invalid or corrupted image file.")