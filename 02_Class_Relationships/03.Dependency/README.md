# Dependency Relationship in Python

## 1. What is Dependency?

Dependency represents a **USES relationship** between two classes.

One class temporarily uses another class to perform a particular operation without necessarily maintaining a long-term reference to it.

Example: A `ReportGenerator` uses an exporter to export report data.

## 2. Problem Statement

Design a report generation system with:

- `CSVExporter` — exports data to CSV.
- `PDFExporter` — exports data to PDF.
- `ReportGenerator` — generates a report using an exporter.

The `ReportGenerator` should work with different exporters without changing its implementation.

## 3. Initial Design Reasoning

My reasoning:

- `ReportGenerator` is not a type of `CSVExporter` or `PDFExporter`.
- It doesn't own the exporters.
- It only needs an exporter to perform a particular operation.
- Therefore, this is a Dependency relationship.

The exporter is passed as a method parameter rather than stored as an instance attribute.

## 4. Implementation

```python
class CSVExporter:
    def export(self, data):
        print("Exported Data to CSV Successfully")


class PDFExporter:
    def export(self, data):
        print("Exported Data to PDF Successfully")


class ReportGenerator:
    def generate_report(self, data, exporter):
        exporter.export(data)


data = {"name": "Model", "accuracy": 95}

generator = ReportGenerator()

csv_exporter = CSVExporter()
pdf_exporter = PDFExporter()

generator.generate_report(data, csv_exporter)
generator.generate_report(data, pdf_exporter)
```

## 5. Dependency vs Association

### Dependency — Temporary use

```python
class ReportGenerator:
    def generate_report(self, data, exporter):
        exporter.export(data)
```

- Exporter is received as a method parameter.
- It is used only during the method execution.
- The `ReportGenerator` does not maintain a reference to it.

### Association — Maintained relationship

```python
class ReportGenerator:
    def __init__(self, exporter):
        self.exporter = exporter

    def generate_report(self, data):
        self.exporter.export(data)
```

- Exporter is stored as an instance attribute.
- The `ReportGenerator` maintains a reference to it.
- The relationship exists beyond a single method call.

**Important:** These are common modeling distinctions. Dependency and association terminology can overlap depending on the UML model and domain.

## 6. Important Learning: Duck Typing and Polymorphism

The `ReportGenerator` doesn't need to know the concrete exporter type.

It only expects the object to provide an `export(data)` method.

We can introduce another exporter:

```python
class JSONExporter:
    def export(self, data):
        print("Exported Data to JSON Successfully")
```

No changes are required in `ReportGenerator`.

This demonstrates:

- Duck typing: Python allows objects to be used based on the behavior they provide.
- Polymorphism: Different objects respond to the same method call with their own implementations.
- Loose coupling: `ReportGenerator` doesn't depend on specific exporter implementations.

## 7. Instance Method vs Static Method

Initially, I considered making `export()` a static or class method because it didn't appear to need `self`.

Key distinction:

- Instance method: receives `self` and can access instance state.
- Class method: receives `cls` and can access class state.
- Static method: receives neither automatically.

We used instance methods because exporters may later maintain configuration such as file paths, formatting options, or export settings.

## 8. Interview-Ready Explanation

Dependency is a relationship where one class temporarily uses another class to perform an operation.

For example, a `ReportGenerator` can receive an exporter through a method parameter and invoke its `export()` method. Since the exporter is not stored as an instance attribute, the generator doesn't maintain a structural relationship with it.

This also allows us to use different exporter implementations without modifying the report generator.

## 9. Questions to Remember

1. Why is this not inheritance?  
   Because a report generator is not a type of exporter.

2. Why is this dependency rather than a maintained association in our example?  
   Because the exporter is passed as a method parameter and isn't stored.

3. Can we add a JSON exporter without changing ReportGenerator?  
   Yes, as long as it implements the expected `export(data)` behavior.

4. Does Python enforce dependency or association?  
   No. These are design relationships that we express through how objects are used and referenced.

## 10. Key Takeaway

Before choosing a relationship, ask:

- IS-A? → Inheritance
- HAS-A with strong ownership/lifecycle dependency? → Composition
- HAS-A with independent lifecycle? → Aggregation
- Maintains a reference to and interacts with another object? → Association
- Temporarily uses another object? → Dependency

Focus on object responsibilities, ownership, lifecycle, and references rather than choosing relationships based only on syntax.
