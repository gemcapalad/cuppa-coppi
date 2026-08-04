from pydantic import BaseModel

# title, content, rating
# we can use from typing import Optional for completely optional fields
# ex. rating: Optional[int] = None
class Roast(BaseModel):
    title: str
    content: str
    rating: int
    has_image: bool = False

