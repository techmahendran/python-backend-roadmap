class Task:
    def __init__(self, title: str, completed: bool = False):
        self.title = title
        self.completed = completed

    def mark_complete(self) -> None:
        self.completed = True

    def __repr__(self) -> str:
        return f"Task(title={self.title!r}, completed={self.completed})"

class PriorityTask(Task):
    def __init__(self, title: str, priority: str):
        super().__init__(title)
        self.priority = priority

task = PriorityTask("Study OOP", "high")
task.mark_complete()
print(task)

# Concepts to learn:
# class/object, constructor, instance/class attributes, inheritance,
# encapsulation, polymorphism, abstraction, composition, dataclasses.
