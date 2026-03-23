from praktikum.ingredient import Ingredient
import praktikum.ingredient_types as ingredient_types
from test_data import *


class TestIngredient:

    def test_type_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, INGREDIENT_FILLING_NAME, INGREDIENT_FILLING_PRICE)
        
        assert ingredient.type == ingredient_types.INGREDIENT_TYPE_FILLING

    def test_name_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, INGREDIENT_FILLING_NAME, INGREDIENT_FILLING_PRICE)
        
        assert ingredient.name == INGREDIENT_FILLING_NAME

    def test_price_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_SAUCE, INGREDIENT_SAUCE_NAME, INGREDIENT_SAUCE_PRICE)
        
        assert ingredient.price == INGREDIENT_SAUCE_PRICE

    def test_get_price_positive_result(self, ingredient):
        actual_result = ingredient.get_price()
        
        assert actual_result == INGREDIENT_FILLING_PRICE

    def test_get_name_positive_result(self, ingredient):
        actual_result = ingredient.get_name()
        
        assert actual_result == INGREDIENT_FILLING_NAME

    def test_get_type_positive_result(self, ingredient):
        actual_result = ingredient.get_type()
        
        assert actual_result == ingredient_types.INGREDIENT_TYPE_FILLING
