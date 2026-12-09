# Aggregation — HAS-A Relationship

## 1. What is Aggregation?

Aggregation is a HAS-A relationship between two independent classes.

One class maintains references to objects of another class, but the referenced objects can exist independently of the containing object.

The key characteristic is **independent lifecycle**.

Example:
- Department HAS-A Professor.
- Team HAS-A Employee.
- University HAS-A Student.

If the Department is deleted, the Professor can continue to exist independently.

## 2. Aggregation vs Composition

Both represent HAS-A relationships, but differ in ownership semantics.

| Aggregation | Composition |
|---|---|
| Weaker ownership | Strong ownership |
| Referenced object can exist independently | Part's lifecycle is conceptually tied to the whole |
| Objects can be created and managed independently | Whole conceptually owns its parts |
| Example: Department and Professor | Example: House and Room (in a typical model) |

Important: Creating an object inside a constructor is not, by itself, proof of composition. We must consider the actual ownership and lifecycle relationship.

Python does not automatically enforce aggregation or composition. These are design decisions.

## 3. Practical Example — Department and Professor

### Requirements

**Professor**
- professor_name
- professor_id
- subject

**Department**
- department_name
- department_id
- collection of professors
- add_professor()
- display_professors()

### Design reasoning

1. Professor and Department are separate entities.
2. A Professor can exist independently of a Department.
3. A Department maintains references to Professor objects.
4. Therefore, this is aggregation.

We create Professor objects independently and pass them to the Department.

## 4. Implementation

```python
class Professor:
    def __init__(self, professor_name, professor_id, subject):
        self.professor_name = professor_name
        self.professor_id = professor_id
        self.subject = subject


class Department:
    def __init__(self, department_name, department_id):
        self.department_name = department_name
        self.department_id = department_id
        self.professors = []

    def add_professor(self, professor):
        self.professors.append(professor)

    def display_professors(self):
        if not self.professors:
            print(f"{self.department_name} has no professors")
            return

        for prof in self.professors:
            print(
                f"{prof.professor_name}, "
                f"{prof.professor_id}, "
                f"{prof.subject}"
            )


prof = Professor("Ajay", 1, "CSE")

dep = Department("CSE", 32)
dep.add_professor(prof)

dep.display_professors()
```

### Expected output

```text
Ajay, 1, CSE
```

## 5. Important Concept — Object References

Consider:

```python
prof = Professor("Ajay", 1, "CSE")

dep = Department("CSE", 32)
dep.add_professor(prof)

prof.subject = "AI"

dep.display_professors()
```

Output:

```text
Ajay, 1, AI
```

Why?

- `prof` references a Professor object.
- `dep.professors` stores a reference to that same object.
- No copy of the object is created.
- Changes through either reference are visible through the other.

This is an important Python concept: multiple variables or collections can reference the same mutable object.

## 6. Design Reasoning — Interview Questions

**Q1. Why is this aggregation and not composition?**

The Department maintains references to Professor objects, but Professors can exist independently of the Department. Their lifecycle is not conceptually controlled by the Department. Therefore, this is aggregation.

**Q2. Why pass an existing Professor object instead of creating it inside add_professor()?**

Professor objects are independently created and managed. The Department only needs to maintain references to them. This keeps object creation separate from the Department's responsibility.

**Q3. If the Department object is deleted, will the Professor object also be destroyed?**

Not necessarily. If another reference to the Professor object exists, it remains accessible. Python garbage collection reclaims objects when they are no longer reachable.

**Q4. Does creating an object inside another class's constructor automatically mean composition?**

No. Object creation location alone does not determine the relationship. We must consider ownership and lifecycle semantics.

## 7. Key Takeaways

- Aggregation represents a HAS-A relationship with independent object lifecycles.
- The containing object maintains references to independently existing objects.
- Pass existing objects when the relationship represents aggregation.
- Appending an object to a list stores its reference; it does not automatically create a copy.
- Multiple references can point to the same mutable object.
- Distinguish aggregation from composition based on ownership and lifecycle, not just syntax.

## 8. My Learning Reflection

I initially introduced a Subject class and a subject-to-department mapping, which made the design unnecessarily complicated.

I learned to begin with the actual requirements and introduce additional classes or validation rules only when justified.

The most important learning was understanding that a HAS-A relationship is not enough to identify aggregation or composition. We must reason about the independence and lifecycle of the objects.
