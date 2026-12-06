"""
Lesson 03: Abstraction with Abstract Base Classes

This is a runnable teaching example. DemoModel stands in for the real
ONNX Runtime, PyTorch, and Qualcomm QNN model-loading/inference APIs.
Replace DemoModel with the corresponding runtime-specific code in a
real application.
"""

from abc import ABC, abstractmethod


class DemoModel:
    """Small callable stand-in for a model loaded by a backend."""

    def __init__(self, model_path: str, backend_name: str):
        if not model_path:
            raise ValueError("model_path must not be empty")

        self.model_path = model_path
        self.backend_name = backend_name

    def __call__(self, input_data):
        # Simulate inference; a real runtime returns model output here.
        return {
            "backend": self.backend_name,
            "model_path": self.model_path,
            "input": input_data,
        }


class Backend(ABC):
    """Common contract and shared state for inference backends."""

    def __init__(self):
        # Each backend object owns its own model reference.
        self.model = None

    @abstractmethod
    def load_model(self, model_path):
        """Load a model using the backend-specific runtime."""
        pass

    @abstractmethod
    def run_inference(self, input_data):
        """Run inference using the model loaded by this backend."""
        pass

    def _ensure_model_loaded(self):
        """Shared guard used by child classes before inference."""
        if self.model is None:
            raise RuntimeError("Model has not been loaded")


class OnnxBackend(Backend):
    def load_model(self, model_path):
        self.model = DemoModel(model_path, "ONNX Runtime")
        print("ONNX model loaded successfully")

    def run_inference(self, input_data):
        self._ensure_model_loaded()
        return self.model(input_data)


class PytorchBackend(Backend):
    def load_model(self, model_path):
        self.model = DemoModel(model_path, "PyTorch")
        print("PyTorch model loaded successfully")

    def run_inference(self, input_data):
        self._ensure_model_loaded()
        return self.model(input_data)


class QNNBackend(Backend):
    def load_model(self, model_path):
        self.model = DemoModel(model_path, "Qualcomm QNN")
        print("QNN model loaded successfully")

    def run_inference(self, input_data):
        self._ensure_model_loaded()
        return self.model(input_data)


if __name__ == "__main__":
    input_data = [1.0, 2.0, 3.0]

    # The same interface works with different backend implementations.
    backends = [
        OnnxBackend(),
        PytorchBackend(),
        QNNBackend(),
    ]

    for backend in backends:
        backend.load_model("example_model")
        output = backend.run_inference(input_data)
        print(output)

    # Uncomment to verify that inference before loading raises RuntimeError:
    # unloaded_backend = OnnxBackend()
    # unloaded_backend.run_inference(input_data)
