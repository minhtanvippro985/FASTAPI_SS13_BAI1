from database import Base , engine , get_db
from schemas import DishSchema , DishSchemaUpdate
from services import get_all_dishes , dishes_detail , add_new_dishes , handle_delete_dishes , update_dishes


from sqlalchemy.orm import Session
from fastapi import FastAPI , Depends , Request , HTTPException


Base.metadata.create_all(bind = engine)
app = FastAPI()


@app.get("/menu-items")
def show_items(db : Session = Depends(get_db)):
    results = get_all_dishes(db)
    return {
        "message" : "Danh sach mon an",
        "data" : results
    }


@app.get("/menu-items/{item_id}")
def show_detail_item(item_id:int , db:Session = Depends(get_db)):
   result = dishes_detail(db=db , dishe_id=item_id)
   if result == 1:
       raise HTTPException(status_code=404 , detail="Khong tim thay mon an")
   else:
       return{
           "message" : "Da tim thay mon an",
           "data" : result
       }
   
@app.post("/menu-item")
def add_new_item(new_item :DishSchema , db:Session = Depends(get_db)):
    result_dish = add_new_dishes(dish=new_item , db=db)
    if result_dish == 1:
        raise HTTPException(status_code=400 , detail="Ma da bi trung")
    else:
        return{
            "message" : "Da them duoc mon an moi",
            "data" : result_dish
        } 
    
@app.delete("/menu-item/{item_id}")
def delete_item(dish_id:int , db:Session = Depends(get_db)):
    result_delete = handle_delete_dishes(dish_id= dish_id , db=db)
    if result_delete == 1:
        raise HTTPException(status_code= 404 , detail="Khong tim thay san pham")
    else:
        return{
            "message" : "Da xoa san pham thanh cong",
            "data" : result_delete
        }
    

@app.put("/menu-item/{item_id}")
def update_item(update_item:DishSchemaUpdate , item_id:int , db:Session = Depends(get_db)):
    result_update = update_dishes(dish_id_upd= item_id , dish_update= update_item ,db=db )
    if result_update == 1:
        raise HTTPException(status_code= 404 , detail="Khong tim thay san pham")
    else:
        return{
            "message" : "Da cap nhat san pham thanh cong",
            "data" : result_update
        }
    