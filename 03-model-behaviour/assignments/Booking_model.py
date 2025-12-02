from pydantic import BaseModel,Field, computed_field # type: ignore

# TODO: Create Booking model
# Fields:
# - user_id: int
# - room_id: int
# - nights: int (must be >=1)
# - rate_per_night: float
# Also, add computed field: total_amount = nights * rate_per_night

class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(...,
                        ge = 1)
    rate_per_night: float
    
    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night
    
    
booking = Booking(
    user_id=121,
    room_id=211,
    nights=2,
    rate_per_night=500.0  # <- added
)

print(booking)
print("Total Amount:", booking.total_amount)
