import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger
from praktikum.database import Database
import praktikum.ingredient_types as ingredient_types
from test_data import *


@pytest.fixture
def bun():
    bun = Bun(BLACK_BUN_NAME, BUN_PRICE)

    return bun

@pytest.fixture
def ingredient():
    ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, INGREDIENT_FILLING_NAME, INGREDIENT_FILLING_PRICE)

    return ingredient

@pytest.fixture
def burger():
    burger = Burger()

    return burger

@pytest.fixture
def database():
    database = Database()

    return database
