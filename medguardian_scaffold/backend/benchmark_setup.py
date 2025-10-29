import time
import numpy as np
import tensorflow as tf

def benchmark_inference(model_type="standard"):
    print(f"\nTesting {model_type} TensorFlow setup:")
    
    # Create a simple model
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(10, activation='softmax')
    ])
    
    # Generate random input data
    x = np.random.random((1000, 100))
    
    # Warmup
    _ = model(x[:1])
    
    # Benchmark
    start_time = time.time()
    for _ in range(100):
        _ = model(x)
    end_time = time.time()
    
    print(f"Average inference time: {(end_time - start_time) / 100 * 1000:.2f} ms")
    print(f"Total time for 100 inferences: {(end_time - start_time):.2f} seconds")

if __name__ == "__main__":
    print("TensorFlow version:", tf.__version__)
    print("Num CPUs Available:", len(tf.config.list_physical_devices('CPU')))
    print("Num GPUs Available:", len(tf.config.list_physical_devices('GPU')))
    
    # Test standard TensorFlow
    benchmark_inference("Standard")
    
    # Test with Intel optimizations
    try:
        import intel_tensorflow as itf
        tf.config.threading.set_intra_op_parallelism_threads(12)
        tf.config.threading.set_inter_op_parallelism_threads(12)
        benchmark_inference("Intel-optimized")
    except ImportError:
        print("\nIntel TensorFlow not available")
    
    # Test with OpenVINO
    try:
        import openvino.runtime as ov
        import openvino_tensorflow
        benchmark_inference("OpenVINO-optimized")
    except ImportError:
        print("\nOpenVINO not available")