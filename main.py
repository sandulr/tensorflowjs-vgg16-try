import keras
import tensorflowjs as tfjs
#vgg16  = keras.applications.vgg16.VGG16()
#tfjs.converters.save_keras_model(vgg16, 'models/vgg16/')
mobilenet = keras.applications.mobilenetv2.MobileNetV2()
tfjs.converters.save_keras_model(mobilenet, 'models/mobilenet/')