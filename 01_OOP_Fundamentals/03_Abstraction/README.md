# Lesson 03 — Abstraction with Abstract Base Classes

## Objective

Understand how to define a common interface for different implementations using Python's `abc` module.

The exercise models an inference application that can use three different backends:

- ONNX Runtime
- PyTorch
- Qualcomm QNN

Each backend has its own model-loading and inference implementation, but the rest of the application should interact with them through a consistent interface.

---

## 1. Problem and requirements

Every backend must support two operations:

```python
load_model(model_path)
run_inference(input_data)
```

The implementation differs by backend:

- ONNX uses its ONNX Runtime loading and execution APIs.
- PyTorch uses its PyTorch model-loading and execution APIs.
- QNN uses its Qualcomm QNN runtime APIs.

The calling code should not need to know those internal differences.

---

## 2. Initial reasoning and design

### What should be the abstract class?

Create a parent class named `Backend`.

It represents the common contract that every inference backend must follow.

### Which methods should be abstract?

Both `load_model()` and `run_inference()` should be abstract methods because every concrete backend must provide its own implementation.

```python
from abc import ABC, abstractmethod

class Backend(ABC):

    @abstractmethod
    def load_model(self, model_path):
        pass

    @abstractmethod
    def run_inference(self, input_data):
        pass
```

### Why use an abstract class?

The parent class defines **what every backend must provide**, without deciding how each backend performs the operation.

A class that still has unimplemented abstract methods cannot be instantiated. If a child class does not implement all inherited abstract methods, that child also remains abstract and cannot be instantiated.

This catches an incomplete backend implementation when we try to create an object.

---

## 3. What belongs in the parent versus the child?

This was an important design question in the exercise.

### Parent class: common state and contract

All backend objects begin with no model loaded. Therefore, the parent constructor initializes the common instance state:

```python
def __init__(self):
    self.model = None
```

This is an **instance attribute**, not a class attribute.

Each backend object owns its own model reference:

- `onnx_backend.model`
- `pytorch_backend.model`
- `qnn_backend.model`

The objects should not share one model reference.

The parent also contains the abstract method declarations. In the implementation, it includes a small shared helper, `_ensure_model_loaded()`, because the check is identical for every backend.

### Child classes: backend-specific behavior

Each child implements:

- How its model is loaded.
- How inference is executed.

For example, the ONNX backend loads an ONNX model and executes it through its runtime. The PyTorch and QNN backends perform the equivalent operations using their own runtimes.

**Key distinction:** Put genuinely common state and behavior in the parent. Put backend-specific implementation details in the child classes.

---

## 4. Important confusions and corrections

### Confusion 1: Why can't we instantiate the abstract class?

The abstract class defines required operations but leaves their implementations to concrete subclasses.

Python prevents instantiation while abstract methods remain unimplemented.

```python
backend = Backend()  # TypeError: abstract class cannot be instantiated
```

We instantiate a concrete implementation instead:

```python
backend = OnnxBackend()
```

### Confusion 2: Where should the actual inference implementation live?

It belongs in each child class.

The ONNX, PyTorch, and QNN runtimes have different APIs and execution behavior. The parent defines the common `run_inference()` requirement, while each child supplies its own implementation.

### Confusion 3: How can `run_inference()` access the model loaded earlier?

Use an instance attribute:

```python
self.model = ...
```

A local variable such as:

```python
onnx_model = ...
```

exists only inside `load_model()`. It is not available to a later method call.

Using `self.model` stores the model on the object, so another method on that same object can access it.

### Confusion 4: Where should `self.model = None` be initialized?

Initialize it in the parent class's `__init__()` because every backend starts in the same initial state.

It must be an instance attribute. Each backend object needs independent model state.

### Confusion 5: Does a child automatically call the parent constructor?

If a child class does not define its own `__init__()`, it inherits the parent's constructor. So creating `OnnxBackend()` automatically runs `Backend.__init__()`.

If a child defines its own constructor, it must call `super().__init__()` when it needs the parent's initialization:

```python
class OnnxBackend(Backend):
    def __init__(self):
        super().__init__()
```

There is no need to add this constructor to every child if they do not need their own initialization.

### Confusion 6: What if inference is called before loading a model?

The backend object exists, but it is not ready to run inference.

We represent this state with `self.model = None` and check before inference:

```python
if self.model is None:
    raise RuntimeError("Model has not been loaded")
```

`RuntimeError` is appropriate because the operation is being attempted while the object is in an invalid state for that operation.

### Confusion 7: Exception handling during model loading

Avoid a bare `except:` because it catches exceptions beyond ordinary application errors.

When wrapping a real runtime's loading error, catch the specific exception where possible. If wrapping a broader exception, preserve the original cause:

```python
try:
    self.model = load_with_runtime(model_path)
except Exception as error:
    raise RuntimeError("Failed to load model") from error
```

Do not add exception handling that hides useful runtime error details.

---

## 5. Final implementation

See [`implementation.py`](implementation.py).

The file uses a small `DemoModel` stand-in so the example can run without installing ONNX Runtime, PyTorch, or QNN. It demonstrates the object design and method flow; it is **not** a real integration with those runtimes.

The important structure is:

```text
Backend (abstract)
├── common state: self.model = None
├── abstract: load_model(model_path)
├── abstract: run_inference(input_data)
└── shared helper: _ensure_model_loaded()

OnnxBackend
├── implements load_model()
└── implements run_inference()

PytorchBackend
├── implements load_model()
└── implements run_inference()

QNNBackend
├── implements load_model()
└── implements run_inference()
```

---

## 6. How the application uses the backends

The caller uses the same method names regardless of the concrete backend:

```python
backends = [
    OnnxBackend(),
    PytorchBackend(),
    QNNBackend(),
]

for backend in backends:
    backend.load_model("example_model")
    output = backend.run_inference(input_data)
```

The caller does not need separate inference-call logic for each backend.

This is the practical benefit of a common interface.

---

## 7. OOP concepts demonstrated

| Concept | How it appears in this exercise |
|---|---|
| Abstraction | `Backend` defines the operations every backend must provide while hiding runtime-specific details. |
| Inheritance | `OnnxBackend`, `PytorchBackend`, and `QNNBackend` inherit from `Backend`. |
| Polymorphism | The same `load_model()` and `run_inference()` calls work with different backend objects, invoking their respective implementations. |
| Encapsulation | Each backend object keeps its loaded model in its own `self.model` attribute. |

### Abstraction versus encapsulation

- **Abstraction:** Exposes the operations a caller needs and hides implementation complexity.
- **Encapsulation:** Keeps an object's state and the operations that manage that state together, helping protect valid object state.

They are related but solve different design problems.

---

## 8. What to remember

1. Use `ABC` when you want an explicit abstract base class.
2. Use `@abstractmethod` to declare operations that concrete subclasses must implement.
3. The abstract parent defines the contract; child classes provide backend-specific behavior.
4. Common instance state can be initialized in the parent constructor.
5. Use `self.attribute` to retain state across method calls on the same object.
6. If a child does not define `__init__()`, it inherits the parent's constructor.
7. If a child defines its own `__init__()`, use `super().__init__()` when parent initialization is needed.
8. Validate the object's state before performing an operation that depends on it.
9. A consistent interface lets calling code work with different implementations without knowing their internal details.

**Python note:** ABCs enforce that abstract methods are implemented before instantiation, but Python does not strictly verify that every child method has exactly the same parameter signature. Keep the signatures consistent as a design responsibility.

---

## 9. Interview questions to revisit

1. What is abstraction? How is it different from encapsulation?
2. Why would you use an abstract base class?
3. What is the purpose of `ABC` and `@abstractmethod`?
4. Can an abstract class have a constructor, instance variables, or concrete methods?
5. What happens if a child class does not implement all abstract methods?
6. What is the difference between an instance attribute and a class attribute?
7. What does `super().__init__()` do?
8. How does this example demonstrate polymorphism?
9. Why is a common interface useful when supporting multiple inference runtimes?
10. How would you prevent inference before a model has been loaded?

---

## 10. Learning reflection

The key design idea from this exercise:

> Different inference backends can have different internal implementations while exposing the same interface to the rest of the application.

The parent class describes the contract. Each child class fulfills that contract using its own runtime.

This is useful in ML systems because an application can switch between inference backends without requiring the calling code to be rewritten around each backend's internal implementation.
