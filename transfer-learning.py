import tensorflow as tf
base = tf.keras.applications.MobileNetV2(include_top=False, input_shape=(224, 224, 3))
base.trainable = False
model = tf.keras.Sequential([
    base,
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(1, activation="sigmoid")
])
