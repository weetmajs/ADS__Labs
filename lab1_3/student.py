from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Student:
    surname: str
    name: str
    course: int
    student_id: int
    birthdate: date

    def born_in_winter(self) -> bool:
        m = self.birthdate.month
        return m == 12 or m == 1 or m == 2

    def to_row(self) -> str:
        return f"{self.student_id:>8} | {self.surname:<12} | {self.name:<12} | {self.course:^5} | {self.birthdate.isoformat()}"
