# Association — Relationship Between Independent Classes

## 1. What is Association?

Association represents a relationship between two independent classes where their objects interact with or communicate with each other.

Neither class necessarily owns the lifecycle of the other.

Examples:
- Student enrolls in Course.
- Doctor treats Patient.
- Customer places Order.

Both objects can exist independently even if their relationship ends.

## 2. Types of Association

Association can be classified based on how objects navigate or reference each other.

- **Unidirectional association:** One object maintains a reference to another object.
- **Bidirectional association:** Both objects maintain references to each other.

Association can also have different cardinalities:

- One-to-one
- One-to-many
- Many-to-one
- Many-to-many

Our example demonstrates a bidirectional many-to-many association.

## 3. Practical Example — Student and Course Management

### Requirements

**Student**
- student_id
- student_name
- courses

**Course**
- course_id
- course_name
- students

Operations:
- A student can enroll in multiple courses.
- A course can have multiple students.
- We should retrieve courses for a student.
- We should retrieve students enrolled in a course.

### Design reasoning

1. Student and Course are independent entities.
2. Neither object owns the lifecycle of the other.
3. A student can exist without enrolling in a course.
4. A course can exist without having students.
5. Both classes need to access the relationship.
6. Therefore, we use bidirectional association.

## 4. Implementation

```python
class Student:
    def __init__(self, student_id, student_name):
        self.student_id = student_id
        self.student_name = student_name
        self.courses = []

    def enroll(self, course):
        if course in self.courses:
            return

        self.courses.append(course)
        course.students.append(self)

    def get_courses(self):
        return self.courses


class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name
        self.students = []

    def get_students(self):
        return self.students


course = Course(1, "CSE")
course2 = Course(2, "ECE")

stud1 = Student(101, "Deepya")
stud2 = Student(102, "Deepy")

stud1.enroll(course)
stud2.enroll(course)
stud2.enroll(course2)

print([student.student_name for student in course.get_students()])
print([course.course_name for course in stud2.get_courses()])
```

### Expected output

```text
['Deepya', 'Deepy']
['CSE', 'ECE']
```

## 5. Important Concept — Bidirectional Association

Consider:

```python
def enroll(self, course):
    self.courses.append(course)
    course.students.append(self)
```

Two operations happen:

1. Student maintains a reference to Course.
2. Course maintains a reference to Student.

The same objects are referenced from both sides.

### Why is synchronization important?

If we update only one side, the relationship becomes inconsistent.

For example, if we remove a student from a course, we must also remove that course from the student's course collection.

```python
course.students.remove(stud1)
stud1.courses.remove(course)
```

Removing a relationship does not mean deleting either object.

## 6. Important Concept — Object References

Consider:

```python
stud1.enroll(course)

stud1.courses[0].course_name = "Computer Science"

print(course.course_name)
```

Output:

```text
Computer Science
```

Why?

- `course` references a Course object.
- `stud1.courses[0]` references the same Course object.
- Adding an object to a list does not automatically create a copy.
- Changes made through one reference are visible through other references.

## 7. Design Improvements

### Prevent duplicate relationships

Before adding a course, check whether the student is already enrolled.

```python
if course in self.courses:
    return
```

### Keep both sides synchronized

Whenever enrollment or removal happens, update both collections.

For a larger system, relationship management could be moved into a separate EnrollmentService.

### Naming conventions

Python uses snake_case for methods:

- get_courses()
- get_students()
- enroll()

### Returning objects vs names

Return actual objects when callers need to access their attributes or methods.

Return names or other simplified representations when the requirement is specifically to display or export that information.

## 8. Interview Questions

**Q1. What is association?**

Association is a relationship where two independent classes interact with each other without necessarily owning one another.

**Q2. What is bidirectional association?**

Both objects maintain references to each other, allowing navigation from either side.

**Q3. What is unidirectional association?**

Only one object maintains a reference to the other.

**Q4. Why must both collections be updated during enrollment?**

To maintain consistency between the two sides of the bidirectional relationship.

**Q5. What happens if we delete a Student object?**

The Course does not automatically remove its reference to the Student. We need explicit relationship cleanup if the application requires it. Python garbage collection does not automatically enforce association rules.

## 9. Key Takeaways

- Association represents interaction between independent objects.
- Bidirectional association allows navigation in both directions.
- Many-to-many association means multiple objects on either side can participate in the relationship.
- Both sides must remain synchronized when maintaining bidirectional references.
- Removing a relationship is different from deleting an object.
- Multiple references can point to the same mutable object.

## 10. My Learning Reflection

I learned that two independent classes can maintain references to each other without one owning the other.

I implemented bidirectional association by allowing Student and Course to maintain references to each other.

I also understood why updating both sides is important and how modifying an object through one reference affects the same object accessed through another reference.
