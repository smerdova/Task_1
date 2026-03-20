import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger
from praktikum.database import Database
import praktikum.ingredient_types as ingredient_types


@pytest.fixture
def bun():
    bun = Bun('black bun', 300)

    return bun

@pytest.fixture
def ingredient():
    ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, 'dinosaur', 200)

    return ingredient

@pytest.fixture
def burger():
    burger = Burger()

    return burger

@pytest.fixture
def database():
    database = Database()

    return database
