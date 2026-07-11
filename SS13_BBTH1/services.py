from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import MenuModel
from fastapi import FastAPI , HTTPException
from schemas import DishSchemaUpdate



def get_all_dishes(db:Session):
    results = db.query(MenuModel).all()
    return results


def dishes_detail(db:Session , dishe_id:int):
    check = db.query(MenuModel).filter(MenuModel.id == dishe_id).first()
    if check is None:
        return 1
    else: 
        return check

def add_new_dishes(db:Session , dish):
    new_dish = MenuModel(
        dish_code  = dish.dish_code,
        dish_name = dish.dish_name,
        calorie_count = dish.calorie_count,
        price = dish.price
    )
    try:
        db.add(new_dish)
        db.commit()
        db.refresh(new_dish)
        return new_dish
    except IntegrityError:
        db.rollback()
        return 1

def handle_delete_dishes(db:Session , dish_id:int):
    check = db.query(MenuModel).filter(MenuModel.id == dish_id).first()
    if check is None:
        return 1
    else:
        try:
            db.delete(check)
            db.commit()
            return check
        except IntegrityError:
            raise HTTPException(status_code= 500 , detail="")

def update_dishes(db:Session , dish_update , dish_id_upd :int):
    check = db.query(MenuModel).filter(MenuModel.id == dish_id_upd).first()
    if check is None:
        return 1
    else:
        try:
            # check.dish_code = dish_update.dish_code
            check.dish_name = dish_update.dish_name
            check.calorie_count = dish_update.calorie_count
            check.price = dish_update.price
            db.commit()
            db.refresh(check)
            return check
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code= 500 , detail="")

def API_RESPONSE():
    pass