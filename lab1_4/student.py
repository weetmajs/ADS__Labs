from dataclasses import dataclass


@dataclass
class Student:
    surname: str
    total: int
    missed: int

    def rate(self):
        return self.missed / self.total

    def to_row(self):
        return f"{self.surname:<10} | {self.total:^5} | {self.missed:^6} | {self.rate():.2f}"
