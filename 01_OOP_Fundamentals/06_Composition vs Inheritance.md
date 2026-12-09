# Composition — HAS-A Relationship

## 1. What is Composition?

Composition represents a **HAS-A relationship** between classes.

When one class needs an object of another class to perform its responsibilities, we can use composition.

Instead of inheriting the other class, we create or receive an instance of that class and collaborate with it.

### Example

An `InferenceEngine` has:
- A `Model`
- A `Tokenizer`

An inference engine is not a type of model or tokenizer. It uses both objects to perform inference.

Therefore, composition is the appropriate design choice.

---

## 2. Composition vs Inheritance

| Inheritance | Composition |
|---|---|
| Represents an IS-A relationship | Represents a HAS-A relationship |
| Child class inherits from parent | One class contains/references another object |
| Used to specialize existing behavior | Used to combine independent responsibilities |
| Example: FullTimeEmployee IS an Employee | Example: InferenceEngine HAS-A Model |

### Reasoning

When deciding between inheritance and composition, ask:

1. Are these classes different concepts with separate responsibilities?
2. Does one class need another object's functionality to perform its work?
3. Is the relationship HAS-A rather than IS-A?

If the relationship is HAS-A, composition is generally a good choice.

---

## 3. Practical Example — ML Inference System

### Problem

Design a simple ML inference system with the following responsibilities:

**Model**
- Loads a model.
- Performs prediction using input data.

**Tokenizer**
- Converts input text into token IDs.
- Converts token IDs back into text.

**InferenceEngine**
- Coordinates the inference process.
- Uses the tokenizer to encode input.
- Uses the model to perform prediction.
- Uses the tokenizer to decode the output when applicable.

### Class relationships

- InferenceEngine HAS-A Model.
- InferenceEngine HAS-A Tokenizer.

We use composition because the inference engine depends on these objects but is not a specialized version of either class.

---

## 4. Constructor Dependency Injection

We decided to pass the model and tokenizer objects through the `InferenceEngine` constructor.

```python
class InferenceEngine:
    def __init__(self, model, tokenizer):
        self.model = model
        self.tokenizer = tokenizer
```

This approach is called **constructor dependency injection**.

Instead of creating dependencies inside the `InferenceEngine`, we create them externally and pass them into the object.

### Why use dependency injection?

1. **Flexibility:** We can replace one model or tokenizer implementation without modifying the inference engine.
2. **Testability:** We can pass mock or dummy objects during testing.
3. **Reusability:** The same inference engine can work with different compatible model and tokenizer implementations.
4. **Loose coupling:** The inference engine does not need to construct or manage specific implementations of its dependencies.

### Alternative approach

We could create the model and tokenizer inside the inference engine constructor.

However, this would tightly couple the engine to those specific implementations and make replacing them more difficult.

Passing dependencies externally gives us more control over object creation.

---

## 5. Important Design Takeaways

- Composition represents a HAS-A relationship.
- Inheritance represents an IS-A relationship.
- Prefer composition when combining independent classes with separate responsibilities.
- A class can use another object's methods through a reference to that object.
- Constructor injection is one way to provide dependencies.
- Composition helps build flexible, reusable, and testable systems.

---

## 6. Interview-Ready Explanation

I use composition when a class needs the functionality of another independent class but does not represent a specialized version of that class.

For example, an inference engine needs a model and a tokenizer to perform inference. Instead of inheriting from these classes, it maintains references to their objects and delegates the relevant responsibilities to them.

This makes the design modular, flexible, and easier to test.

---

## 7. Important Distinction

**Composition vs Dependency Injection**

These concepts are related but not identical:

- Composition is the design relationship: one object contains or collaborates with another object.
- Dependency injection is a technique for providing the required dependency from outside.

In our example, the inference engine uses composition, and constructor injection is the technique used to provide its dependencies.
