
import tensorflow_datasets as tfds

dataset, info = tfds.load(
    "cats_vs_dogs",
    split="train",
    as_supervised=True,
    with_info=True,
    data_dir="tfds_data"
)

print("Dataset downloaded successfully!")
print(info)
