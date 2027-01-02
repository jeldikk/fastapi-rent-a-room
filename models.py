from sqlmodel import Field, SQLModel


class Room(SQLModel, table=True):

    __tablename__: str = "rooms"
    id: int = Field(primary_key=True, default=None)
    name: str = Field(max_length=250)
    price_per_name: str = Field()
    bedrooms: float = Field(multiple_of=0.5)
    bathrooms: float = Field(multiple_of=0.5)