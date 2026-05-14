class TimetableGenerator:
    def __init__(self):
        self.days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        self.classes = ["Math", "Science", "History", "English", "Computer Science"]
        self.teachers = ["Mr. Smith", "Ms. Johnson", "Mr. Davis", "Ms. Thompson", "Mr. Lee"]
        self.rooms = ["Room 1", "Room 2", "Room 3", "Room 4", "Room 5"]
        self.schedules = {}

    def generate_timetable(self):
        for day in self.days:
            self.schedules[day] = []
            for i in range(5):
                self.schedules[day].append({
                    "class": self.classes[i],
                    "teacher": self.teachers[i],
                    "room": self.rooms[i],
                    "time": f"{8+i}:00 - {9+i}:00"
                })

    def print_timetable(self):
        for day, schedule in self.schedules.items():
            print(f"Timetable for {day}:")
            for i, class_info in enumerate(schedule):
                print(f"{i+1}. {class_info['class']} - {class_info['teacher']} - {class_info['room']} - {class_info['time']}")
            print()

    def add_class(self, day, class_info):
        self.schedules[day].append(class_info)

    def remove_class(self, day, class_name):
        self.schedules[day] = [class_info for class_info in self.schedules[day] if class_info["class"] != class_name]

generator = TimetableGenerator()
generator.generate_timetable()
generator.print_timetable()
generator.add_class("Monday", {
    "class": "Physics",
    "teacher": "Mr. Brown",
    "room": "Room 6",
    "time": "10:00 - 11:00"
})
generator.print_timetable()
generator.remove_class("Monday", "Math")
generator.print_timetable()