from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict, Optional


class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: Optional[bool] = None
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['am.com', 'cm.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        raise ValueError('Age should be between 0 and 100')


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')


patient_info = {
    'name': 'Arif',
    'email': 'arif@am.com',
    'age': '28',
    'weight': 75.2,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'phone': '2353462'}
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)
