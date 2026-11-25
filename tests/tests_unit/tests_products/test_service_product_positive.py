import uuid
from unittest.mock import Mock, MagicMock
from uuid import UUID

from schemas.schema_product import CreateProduct, PutNewProduct, ReduceStockOfProduct
from services.service_product import ServiceProducts


class TestServiceProductPositive:
    def test_create_new_product(self):
        db = Mock()  # declara inicialmente a variavel que armazenara o Mock()
        db.execute.return_value.mappings.return_value.first.return_value = {
            # chama a função execute e retorna seu valor, assim como o mappings e o first
            "id": 1,
            "name": "Mascara",
            "description": "Gives you more powerfull",
            "category": "Makeup",
            "price": 39.99,
            "quantity_in_stock": 12,
            "in_stock": True,
            "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        }
        print(db)
        product = CreateProduct(
            # cria um objeto com o tipo "CreateProduct" passando os dados que serao enviados durante o metodo
            name="Mascara",
            description="Gives you more powerfull",
            category="Makeup",
            price=39.99,
            quantity_in_stock=12,
            in_stock=True,
            img_product_url="https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
        )
        print(db)
        service = ServiceProducts(db)  # declara o service passando o db (mockado) como parametro
        result = service.create_products(
            product)  # cria a variavel resultado que sera usada para analisar os valores finais de criação passando o objeto de produto na funçao que sera testada

        # realiza o assert passando os valores do result e realizando a comparação de dados
        assert result["id"] == 1
        assert result["name"] == "Mascara"
        assert result["description"] == "Gives you more powerfull"
        assert result["category"] == "Makeup"
        assert result["price"] == 39.99
        assert result["quantity_in_stock"] == 12
        assert result["in_stock"] == True
        assert result["img_product_url"] == "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        db.execute.assert_called_once()  # verifica se a ação do "db.execute" foi chamada apenas uma vez
        db.commit.assert_called_once()  # verifica se a ação do "db.commit" foi chamada apenas uma vez

    def test_call_all_products(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.all.return_value = [
            {
                "id": 1,
                "name": "Mascara",
                "description": "Gives you more powerfull",
                "category": "Makeup",
                "price": 39.99,
                "quantity_in_stock": 12,
                "in_stock": True,
                "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
            },
            {
                "id": 2,
                "name": "LipBloossy",
                "description": "Red Vibrant Color",
                "category": "Makeup",
                "price": 49.99,
                "quantity_in_stock": 42,
                "in_stock": True,
                "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
            }
        ]
        service = ServiceProducts(db)
        result = service.get_products()
        # verificando os valores do primeiro produto
        assert result[0]["id"] == 1
        assert result[0]["name"] == "Mascara"
        assert result[0]["description"] == "Gives you more powerfull"
        assert result[0]["category"] == "Makeup"
        assert result[0]["price"] == 39.99
        assert result[0]["quantity_in_stock"] == 12
        assert result[0]["in_stock"] == True
        assert result[0]["img_product_url"] == "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        # verificando os valores do segundo produto
        assert result[1]["id"] == 2
        assert result[1]["name"] == "LipBloossy"
        assert result[1]["description"] == "Red Vibrant Color"
        assert result[1]["category"] == "Makeup"
        assert result[1]["price"] == 49.99
        assert result[1]["quantity_in_stock"] == 42
        assert result[1]["in_stock"] == True
        assert result[1]["img_product_url"] == "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
        print(result)
        db.execute.assert_called_once()

    def test_call_product_by_id(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = {
            "id": 1,
            "name": "Mascara",
            "description": "Gives you more powerfull",
            "price": 39.99,
            "quantity_in_stock": 12,
            "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
        }

        id_product = 1

        service = ServiceProducts(db)
        result = service.get_product_by_id(id_product)
        assert result["id"] == id_product
        assert result["name"] == "Mascara"
        assert result["description"] == "Gives you more powerfull"
        assert result["price"] == 39.99
        assert result["quantity_in_stock"] == 12
        assert result["img_product_url"] == "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        db.execute.assert_called_once()

    def test_put_new_data_in_product(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = {
            "message": "The product has been updated",
            "product": {
                "id": 1,
                "name": "Mascara",
                "description": "Gives you more powerfull",
                "price": 39.99,
                "quantity_in_stock": 12,
                "in_stock": True
            }
        }

        id_product = int(1)
        new_product = PutNewProduct(
            name="Maskara",
            description="Gives you ever more",
            price=29.99,
            quantity_in_stock=0,
            in_stock=False
        )
        service = ServiceProducts(db)
        result = service.put_product(id_product, new_product)
        print(result)
        assert result["product"]["id_product"] == id_product
        assert result["product"]["name"] == "Maskara"
        assert result["product"]["description"] == "Gives you ever more"
        assert result["product"]["price"] == 29.99
        assert result["product"]["quantity_in_stock"] == 0
        assert result["product"]["in_stock"] == False
        db.execute.assert_called_once()
        db.commit.assert_called_once()

    def test_delete_product(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = {
            "message": "The product has been deleted!"
        }
        service = ServiceProducts(db)
        result = service.delete_product(1)
        assert result["message"] == "The product has been deleted!"
        db.execute.assert_called_once()
        db.commit.assert_called_once()

    def test_reduce_stock_in_one(self):
        db = Mock()

        result_select = Mock()
        result_select.fetchone.return_value = (10,)

        result_update = Mock()
        result_update.rowcount = 1

        result_final = Mock()
        result_final.mappings.return_value.first.return_value = {
            "name": "Mask",
            "quantity_in_stock": 9,
            "in_stock": True
        }

        db.execute.side_effect = [
            result_select,
            result_update,
            result_final
        ]

        service = ServiceProducts(db)

        result = service.reduce_stock(
            id_product=1,
            quantity_reduced=ReduceStockOfProduct(quantity_in_stock=1)
        )

        assert result["quantity_in_stock"] == 9
        assert result["in_stock"] is True

        db.execute.assert_called()
        db.commit.assert_called_once()

    def test_reduce_stock_in_all_products(self):
        db = Mock()
        result_select = Mock()
        result_select.fetchone.return_value = (10,)

        result_update = Mock()
        result_update.rowcount = 1

        result_status = Mock()

        result_final = Mock()
        result_final.mappings.return_value.first.return_value = {
            "name": "Mask",
            "quantity_in_stock": 0,
            "in_stock": False
        }

        db.execute.side_effect = [
            result_select,
            result_update,
            result_status,
            result_final
        ]

        service = ServiceProducts(db)
        result = service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=10))
        assert result["quantity_in_stock"] == 0
        assert result["in_stock"] == False
        db.execute.assert_called()
        db.commit.assert_called()



