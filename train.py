import tensorflow as tf  # type: ignore
from tensorflow.keras import layers, models

train_data = tf.keras.utils.image_dataset_from_directory(
    "clean_dataset",
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=(128, 128),
    batch_size=32
)

val_data = tf.keras.utils.image_dataset_from_directory(
    "clean_dataset",
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=(128, 128),
    batch_size=32
)
#cnn model
model = models.Sequential([
    
    layers.Input(shape=(128, 128, 3)),
    layers.Rescaling(1. / 255),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Flatten(),

    layers.Dense(128, activation='relu'),
    layers.Dense(1, activation='sigmoid')
])

#compile
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

#train model
history = model.fit(
    train_data,
    validation_data=val_data,
    epochs=10
)
#saving model
model.save("cat_dog_model.keras")
print("AI model trained successfully!")
