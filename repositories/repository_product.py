from sqlalchemy import text

from database import engine


class RepositoryProducts:
    @staticmethod
    def get_all_products_in_stock():
        sql_get = text("SELECT * FROM products")
        results = engine.execute(sql_get)
        for record in results:
            print("\n", record)


