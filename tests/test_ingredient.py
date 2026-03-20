from praktikum.ingredient import Ingredient
import praktikum.ingredient_types as ingredient_types


class TestIngredient:

    def test_type_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, 'sausage', 300)
        
        assert ingredient.type == ingredient_types.INGREDIENT_TYPE_FILLING

    def test_name_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_FILLING, 'sausage', 300)
        
        assert ingredient.name == 'sausage'

    def test_price_of_ingredient_true(self):
        ingredient = Ingredient(ingredient_types.INGREDIENT_TYPE_SAUCE, 'hot sauce', 100)
        
        assert ingredient.price == 100

    def test_get_price_positive_result(self, ingredient):
        actual_result = ingredient.get_price()
        
        assert actual_result == 200

    def test_get_name_positive_result(self, ingredient):
        actual_result = ingredient.get_name()
        
        assert actual_result == 'dinosaur'

    def test_get_type_positive_result(self, ingredient):
        actual_result = ingredient.get_type()
        
        assert actual_result == ingredient_types.INGREDIENT_TYPE_FILLING
