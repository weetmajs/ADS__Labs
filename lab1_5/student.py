from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    surname: str
    name: str
    course: int
    gender: str
    dorm: bool

    def to_row(self) -> str:
        d = "yes" if self.dorm else "no"
        return f"{self.surname:<10} | {self.name:<10} | {self.course:^5} | {self.gender:^6} | {d:^3}"
