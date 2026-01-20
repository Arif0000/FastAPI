from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patients(BaseModel):
    name: Annotated[
        str,
        Field(
            max_length=50,
            title="Name of Patient",
            description="Name up to 50 characters",
            example=["Arif", "Juhi"]
        )
    ]
    email: EmailStr
    linked_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Optional[bool] = None
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def update_patient_data(patient: Patients):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("updated")


patient_info = {
    "name": "Arif",
    "email": "abc@gmail.com",
    "linked_url": "http://linkedin.com/1322",
    "age": "30",
    "weight": 75.2,
    "contact_details": {"phone": "2353462"}
}

patient1 = Patients(**patient_info)
update_patient_data(patient1)
