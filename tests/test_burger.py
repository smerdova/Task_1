from unittest.mock import Mock
import praktikum.ingredient_types as ingredient_types
from test_data import *


class TestBurger:

    def test_set_buns_positive_result(self,  burger):
        bun_mock = Mock()
        bun_mock.get_name.return_value = WHITE_BUN_NAME
        bun_mock.get_price.return_value = BUN_PRICE
        burger.set_buns(bun_mock)
        actual_result = burger.get_receipt()
                
        assert WHITE_BUN_NAME in actual_result

    def test_add_ingredient_positive_result(self, burger):
        ingredient_mock = Mock()
        ingredient_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_mock.name = INGREDIENT_FILLING_NAME
        ingredient_mock.price = INGREDIENT_FILLING_PRICE
        burger.add_ingredient(ingredient_mock)
        
        assert len(burger.ingredients) == 1

    def test_remove_ingredient_positive_result(self, burger):
        ingredient_mock = Mock()
        ingredient_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_mock.name = INGREDIENT_FILLING_NAME
        ingredient_mock.price = INGREDIENT_FILLING_PRICE
        burger.add_ingredient(ingredient_mock)
        burger.add_ingredient(ingredient_mock)
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1

    def test_move_ingredient_positive_result(self, burger):
        ingredient_filling_mock = Mock()
        ingredient_filling_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_filling_mock.name = INGREDIENT_FILLING_NAME
        ingredient_filling_mock.price = INGREDIENT_FILLING_PRICE
        ingredient_souse_mock = Mock()
        ingredient_souse_mock.type = ingredient_types.INGREDIENT_TYPE_SAUCE
        ingredient_souse_mock.name = INGREDIENT_SAUCE_NAME
        ingredient_souse_mock.price = INGREDIENT_SAUCE_PRICE
        burger.add_ingredient(ingredient_filling_mock)
        burger.add_ingredient(ingredient_souse_mock)
        burger.move_ingredient(1, 0)
        
        assert burger.ingredients[1] == ingredient_filling_mock

    def test_get_price_positive_result(self, burger):
        bun_mock = Mock()
        bun_mock.get_price.return_value = BUN_PRICE
        ingredient_mock = Mock()
        ingredient_mock.get_price.return_value = INGREDIENT_FILLING_PRICE
        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
                
        assert burger.get_price() == (BUN_PRICE * 2) + INGREDIENT_FILLING_PRICE

    def test_get_receipt_positive_result(self, burger):
        bun_mock = Mock()
        bun_mock.get_name.return_value = WHITE_BUN_NAME
        bun_mock.get_price.return_value = BUN_PRICE
        ingredient_mock = Mock()
        ingredient_mock.get_type.return_value = ingredient_types.INGREDIENT_TYPE_SAUCE
        ingredient_mock.get_name.return_value = INGREDIENT_SAUCE_NAME
        ingredient_mock.get_price.return_value = INGREDIENT_SAUCE_PRICE
        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
        expected_result =   '(==== ' + WHITE_BUN_NAME + ' ====)\n'   \
                            '= sauce ' + INGREDIENT_SAUCE_NAME + ' =\n'   \
                            '(==== ' + WHITE_BUN_NAME + ' ====)\n'   \
                            '\n'                        \
                            'Price: ' + (str)((BUN_PRICE * 2) + INGREDIENT_SAUCE_PRICE)
        actual_result = burger.get_receipt()

        assert actual_result == expected_result
