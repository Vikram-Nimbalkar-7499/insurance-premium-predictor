from pydantic import BaseModel, Field, computed_field,field_validator
from typing import Annotated, Literal
from config.city_tier import tier_1_cities, tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the user", examples=[34])]
    weight: Annotated[float, Field(..., gt=0, description="Weight of user in kg")]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description="Height of user in meters")]
    income_lpa: Annotated[float, Field(..., gt=0, description="Income in LPA of user")]
    smoker: Annotated[bool, Field(..., description="Is user a smoker")]
    city: Annotated[str, Field(..., description="City of user")]
    occupation: Annotated[
        Literal[
            "retired", "freelancer", "student", "government_job",
            "business_owner", "unemployed", "private_job"
        ],
        Field(..., description="Occupation of user")
    ]

    @field_validator('city')
    @classmethod # In Pydantic v2, @classmethod is used because field validation happens on the class before an instance (self) is created
    def normalize_city(cls, v:str) -> str:
        v = v.strip().title()
        return v

    '''  
        1. Why @classmethod?

        • When FastAPI receives JSON data, Pydantic checks and cleans the raw values first before building the UserInput object.
        • Because the object doesn't exist yet, there is no self. Using @classmethod tells Python that this method belongs to the blueprint (the class) rather than a finished object.

        2. What is cls?

        • cls stands for class (it automatically refers to your UserInput class, similar to how self refers to an instance).
        • Pydantic passes the class itself as the first argument to every @classmethod. Even if you don't use cls inside your function, Python requires it as the first parameter when @classmethod is present.

        3. What is v?

        • v stands for value—it is the actual input value sent by the user for the 'city' field (for example, "  mumbai  " or "pune").
        • Your function cleans it (v.strip().title() turns "  mumbai  " into "Mumbai") and returns the cleaned string so your city_tier check (if self.city in tier_1_cities:) always matches properly.
    '''

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27: 
            return "medium"
        return "low"

    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior" 

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        return 3