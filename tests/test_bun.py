from praktikum.bun import Bun
from test_data import *


class TestBun:

    def test_name_of_bun_true(self):
        bun = Bun(WHITE_BUN_NAME, BUN_PRICE)
        
        assert bun.name == WHITE_BUN_NAME

    def test_price_of_bun_true(self):
        bun = Bun(WHITE_BUN_NAME, BUN_PRICE)
        
        assert bun.price == BUN_PRICE

    def test_get_name_positive_result(self, bun):
        actual_result = bun.get_name()
        
        assert actual_result == BLACK_BUN_NAME

    def test_get_price_positive_result(self, bun):
        actual_result = bun.get_price()
        
        assert actual_result == BUN_PRICE
