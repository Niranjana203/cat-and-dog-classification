
import tensorflow as tf
import numpy as np

# Load trained model
model = tf.keras.models.load_model("cat_dog_model.keras")

# Get image path
image_path = input("Enter image path: ")

# Load image
img = tf.keras.utils.load_img(
    image_path,
    target_size=(128, 128)
)

# Convert image into array
img_array = tf.keras.utils.img_to_array(img)

# Add batch dimension
img_array = tf.expand_dims(img_array, 0)

# Predict
prediction = model.predict(img_array)

# Display result
if prediction[0][0] > 0.5:
    print("Prediction: Dog")
else:
    print("Prediction: Cat")

print("Prediction score:", prediction[0][0])
