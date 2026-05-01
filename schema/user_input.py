from pydantic import BaseModel, Field
from typing import Annotated, Literal


CAR_MODELS = Literal[
    'Fiesta', 'Focus', 'Puma', 'Kuga', 'EcoSport',
    'C-MAX', 'Mondeo', 'Ka+', 'Tourneo Custom', 'S-MAX',
    'B-MAX', 'Edge', 'Tourneo Connect', 'Grand C-MAX', 'KA',
    'Galaxy', 'Mustang', 'Grand Tourneo Connect', 'Fusion',
    'Ranger', 'Streetka', 'Escort', 'Transit Tourneo'
]

class UserInput(BaseModel):
    model        : Annotated[CAR_MODELS, Field(..., examples=['Fiesta'])]
    year         : Annotated[int,   Field(..., ge=1995, le=2025,  examples=[2019])]
    transmission : Annotated[Literal['Automatic', 'Manual', 'Semi-Auto'], Field(..., examples=['Manual'])]
    mileage      : Annotated[int,   Field(..., ge=0, le=300000,   examples=[15944])]
    fuelType     : Annotated[Literal['Petrol', 'Diesel', 'Hybrid', 'Electric', 'Other'], Field(..., examples=['Petrol'])]
    tax          : Annotated[int,   Field(..., ge=0, le=600,      examples=[150])]
    mpg          : Annotated[float, Field(..., ge=0.0, le=150.0,  examples=[57.7])]
    engineSize   : Annotated[float, Field(..., ge=0.0, le=6.0,    examples=[1.0])]