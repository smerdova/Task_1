from unittest.mock import Mock
import praktikum.ingredient_types as ingredient_types


class TestBurger:

    def test_set_buns_positive_result(self,  burger):
        bun_mock = Mock()
        bun_mock.get_name.return_value = 'white bun'
        bun_mock.get_price.return_value = 200
        burger.set_buns(bun_mock)
        actual_result = burger.get_receipt()
                
        assert 'white bun' in actual_result

    def test_add_ingredient_positive_result(self, burger):
        ingredient_mock = Mock()
        ingredient_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_mock.name = 'cutlet'
        ingredient_mock.price = 100
        burger.add_ingredient(ingredient_mock)
        
        assert len(burger.ingredients) == 1

    def test_remove_ingredient_positive_result(self, burger):
        ingredient_mock = Mock()
        ingredient_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_mock.name = 'cutlet'
        ingredient_mock.price = 100
        burger.add_ingredient(ingredient_mock)
        burger.add_ingredient(ingredient_mock)
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1

    def test_move_ingredient_positive_result(self, burger):
        ingredient_filling_mock = Mock()
        ingredient_filling_mock.type = ingredient_types.INGREDIENT_TYPE_FILLING
        ingredient_filling_mock.name = 'dinosaur'
        ingredient_filling_mock.price = 200
        ingredient_souse_mock = Mock()
        ingredient_souse_mock.type = ingredient_types.INGREDIENT_TYPE_SAUCE
        ingredient_souse_mock.name = 'chili sauce'
        ingredient_souse_mock.price = 300
        burger.add_ingredient(ingredient_filling_mock)
        burger.add_ingredient(ingredient_souse_mock)
        burger.move_ingredient(1, 0)
        print(burger.ingredients[1])
        
        assert burger.ingredients[1] == ingredient_filling_mock

    def test_get_price_positive_result(self, burger):
        bun_mock = Mock()
        bun_mock.get_price.return_value = 600
        ingredient_mock = Mock()
        ingredient_mock.get_price.return_value = 70
        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
                
        assert burger.get_price() == 1270

    def test_get_receipt_positive_result(self, burger):
        bun_mock = Mock()
        bun_mock.get_name.return_value = 'white bun'
        bun_mock.get_price.return_value = 200
        ingredient_mock = Mock()
        ingredient_mock.get_type.return_value = ingredient_types.INGREDIENT_TYPE_SAUCE
        ingredient_mock.get_name.return_value = 'chili sauce'
        ingredient_mock.get_price.return_value = 300
        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
        expected_result =   '(==== white bun ====)\n'   \
                            '= sauce chili sauce =\n'   \
                            '(==== white bun ====)\n'   \
                            '\n'                        \
                            'Price: 700'
        actual_result = burger.get_receipt()

        assert actual_result == expected_result
