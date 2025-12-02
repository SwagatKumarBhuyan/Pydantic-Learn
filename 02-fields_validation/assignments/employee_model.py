from pydantic import BaseModel, Field #type: ignore
from typing import Optional

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=20,
        json_schema_extra={
            "description": "Employee Name",
            "example": "Swagat Kumar"
        }
    )
    department: Optional[str] = "General"
    salary: float = Field(..., ge=10000)

emp = Employee(id=1, name="Alice", salary=15000)
print(emp)
