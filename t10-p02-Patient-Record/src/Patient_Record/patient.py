"""Patient records with independent allergy lists."""

from dataclasses import dataclass, field


@dataclass
class Patient:
    name: str
    age: int
    allergies: list[str] = field(default_factory=list)


if __name__ == "__main__":
    first_patient = Patient("Asha", 34)
    first_patient.allergies.append("penicillin")
    second_patient = Patient("Ravi", 41)
    print(first_patient)
    print(second_patient.allergies)
