import tensorflow as tf
datagen = tf.keras.preprocessing.image.ImageDataGenerator(
    rotation_range=20,
    width_shift_range=0.1,
    height_shift_range=0.1,
    horizontal_flip=True
)
# datagen.flow_from_directory("data/train", target_size=(224, 224))
