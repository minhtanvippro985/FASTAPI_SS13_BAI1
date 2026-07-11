from pydantic import BaseModel


class DishSchema(BaseModel):
    dish_code :str
    dish_name :str
    calorie_count :int
    price :float
    
 
class DishSchemaUpdate(BaseModel):
    # dish_code :str
    dish_name :str
    calorie_count :int
    price :float
    
 