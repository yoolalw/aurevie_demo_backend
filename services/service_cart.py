from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from schemas.schema_cart import CartItemCreate, CartItem


class ServiceCarts:
    def __init__(self, db: Session):
        self.db = db

    def post_new_cart(self, id_user: int):
        qry_insert = text(
            """
            INSERT INTO carts (id_user, total_value)
            VALUES (:id_user, :total_value)
            RETURNING *
            """
        )
        qry_select_find_user = text(
            """
            SELECT id
            FROM users
            WHERE id = :id_user
            """
        )
        try:
            result_find_user = self.db.execute(qry_select_find_user, params={"id_user": id_user}).mappings().first()
            if result_find_user is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str("User ID doesnt exists."))
            results = self.db.execute(qry_insert, params={
                "id_user": id_user,
                "total_value": 0
            })
            self.db.commit()
            return results.mappings().first()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def get_all_carts(self):
        qry_select = text("""
            SELECT * FROM carts
        """)
        try:
            result = self.db.execute(qry_select)
            return result.mappings().all()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def get_cart_by_id(self, id_cart: int):
        qry_select_by_id = text("""
            SELECT *
            FROM carts
            WHERE id = :id_cart           
        """)
        try:
            results = self.db.execute(qry_select_by_id, params={"id_cart": id_cart}).mappings().first()
            if results is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The cart ID doesnt exists")
            return results

        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def create_new_cart_item(self, cart_item_create: CartItemCreate, id_cart: int):
        qry_select_product = text(
            """
            SELECT id, price
            FROM products
            WHERE id = :id_product
            """
        )
        qry_insert_cart_item = text(
            """
            INSERT INTO cart_items (id_product, id_cart, quantity, unit_price, subtotal)
            VALUES (:id_product, :id_cart, :quantity, :unit_price, :subtotal)
            RETURNING *
            """
        )
        qry_verify_if_product_already_exists = text(
            """
            SELECT id_product
            FROM cart_items
            WHERE id_product = :id_product AND id_cart = :id_cart
            """
        )
        qry_update_quantity = text(
            """
            UPDATE cart_items
            SET quantity = :quantity, subtotal = :subtotal
            WHERE id_product = :id_product
            RETURNING *
            """
        )
        qry_verify_product_in_stock = text(
            """
            SELECT in_stock
            FROM products
            WHERE id = :id_product
            """
        )
        try:
            results_find_id = self.db.execute(qry_select_product,
                                              params={"id_product": cart_item_create.id_product}).fetchone()
            if results_find_id is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Product ID doesnt exists")
            object_price = results_find_id[1]
            print(object_price)
            results_verify_if_product_are_in_stock = self.db.execute(qry_verify_product_in_stock, params={
                "id_product": cart_item_create.id_product}).fetchone()
            results_get_param_in_stock = results_verify_if_product_are_in_stock[0]
            print(results_get_param_in_stock)
            if results_get_param_in_stock == False:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The product are not in stock.")

            result_find_product_in_cart = self.db.execute(qry_verify_if_product_already_exists,
                                                          params={"id_product": cart_item_create.id_product,
                                                                  "id_cart": id_cart}).mappings().first()
            if result_find_product_in_cart is not None:
                result_updating_quantity = self.db.execute(qry_update_quantity,
                                                           params={"id_product": cart_item_create.id_product,
                                                                   "quantity": cart_item_create.quantity,
                                                                   "subtotal": object_price * cart_item_create.quantity})
                print(result_updating_quantity.mappings().first())
                if result_updating_quantity.rowcount != 0:
                    self.db.commit()
                    return {"message": "This product already exists in your cart!"}

            results_insert_cart_item = self.db.execute(qry_insert_cart_item,
                                                       params={"id_product": cart_item_create.id_product,
                                                               "id_cart": id_cart,
                                                               "quantity": cart_item_create.quantity,
                                                               "unit_price": object_price,
                                                               "subtotal": object_price * cart_item_create.quantity}).mappings().first()
            self.db.commit()
            return status.HTTP_201_CREATED, {"message": "Product added successfully",
                                             "product": results_insert_cart_item}
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def delete_cart(self, id_cart: int):
        qry_delete = text(
            """
            DELETE FROM carts
            WHERE id = :id_cart
            """
        )
        try:
            results = self.db.execute(qry_delete, params={"id_cart": id_cart})
            if results.rowcount == 0:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Cart ID doesnt exists")

            self.db.commit()
            return {"message": "The product has been deleted"}

        except SQLAlchemyError as e:
            raise Exception(e)

    def calculate_total(self, id_cart: int):
        qry_select_subtotal = text(
            """
            SELECT subtotal
            FROM cart_items
            WHERE id_cart = :id_cart
            """
        )
        qry_alter_total_of_cart = text(
            """
            UPDATE carts
            SET total_value = :total_value
            WHERE id = :id_cart
            """
        )
        try:
            results_qry_subtotal = self.db.execute(qry_select_subtotal,
                                                   params={"id_cart": id_cart}).mappings().all()
            if results_qry_subtotal is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Cart Item ID doesnt exists")

            subtotal_selected = results_qry_subtotal
            print(subtotal_selected)
            total_value = sum(item["subtotal"] for item in subtotal_selected)
            print(total_value)

            results_qry_update = self.db.execute(qry_alter_total_of_cart, params={"total_value": round(total_value, 3),
                                                                                  "id_cart": id_cart})
            if results_qry_update.rowcount != 0:
                self.db.commit()
                return {"message": "The total has been changed", "new_value": total_value}
            self.db.commit()

        except SQLAlchemyError as e:
            raise Exception(e)

    def get_cart_with_features(self, id_cart: int):
        return self.calculate_total(id_cart) and self.get_cart_by_id(id_cart)
