import pytest
import requests
import allure
from models import User, Order

BASE_URL = "https://petstore.swagger.io/v2"

# фикстура для сессии (чтобы не создавать каждый раз)
@pytest.fixture(scope="session")
def api_session():
    s = requests.Session()
    yield s
    s.close()

# USER TESTS
@allure.feature("User API")
@allure.story("Создание и удаление пользователя")
def test_create_and_delete_user(api_session):
    with allure.step("Создаём тестового юзера"):
        test_user = User(
            id=999999,
            username="myteststudent2025",
            firstName="Студент",
            lastName="Тестовый",
            email="student@test.ru",
            password="qwerty123",
            phone="+79999999999"
        )
        # pydantic сам делает dict для json
        response = api_session.post(f"{BASE_URL}/user", json=test_user.model_dump())
        assert response.status_code == 200, f"Ошибка создания: {response.text}"

    with allure.step("Проверяем что юзер создался"):
        resp_get = api_session.get(f"{BASE_URL}/user/myteststudent2025")
        assert resp_get.status_code == 200
        gotten_user = User(**resp_get.json())  # валидация pydantic
        assert gotten_user.username == "myteststudent2025"

    with allure.step("Удаляем юзера"):
        del_resp = api_session.delete(f"{BASE_URL}/user/myteststudent2025")
        assert del_resp.status_code == 200

#STORE TESTS
@allure.feature("Store API")
@allure.story("Создание и получение заказа")
def test_create_and_get_order(api_session):
    with allure.step("Создаём заказ"):
        test_order = Order(
            id=88888,
            petId=123,
            quantity=5,
            status="placed",
            complete=True
        )
        resp_post = api_session.post(f"{BASE_URL}/store/order", json=test_order.model_dump())
        assert resp_post.status_code == 200

    with allure.step("Получаем заказ и валидируем"):
        resp_get = api_session.get(f"{BASE_URL}/store/order/88888")
        assert resp_get.status_code == 200
        order_data = Order(**resp_get.json())  # pydantic проверит структуру
        assert order_data.id == 88888
        assert order_data.quantity == 5

    with allure.step("Удаляем заказ чтоб не мусорить"):
        api_session.delete(f"{BASE_URL}/store/order/88888")

@allure.feature("Store API")
def test_get_inventory(api_session):
    with allure.step("Получаем инвентарь магазина"):
        resp = api_session.get(f"{BASE_URL}/store/inventory")
        assert resp.status_code == 200
        inventory = resp.json()
        allure.attach(str(inventory), name="Inventory data", attachment_type=allure.attachment_type.JSON)



        