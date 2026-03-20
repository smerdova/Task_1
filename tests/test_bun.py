from praktikum.bun import Bun


class TestBun:

    def test_name_of_bun_true(self):
        bun = Bun('white bun', 200)
        
        assert bun.name == 'white bun'

    def test_price_of_bun_true(self):
        bun = Bun('white bun', 200)
        
        assert bun.price == 200

    def test_get_name_positive_result(self, bun):
        actual_result = bun.get_name()
        
        assert actual_result == 'black bun'

    def test_get_price_positive_result(self, bun):
        actual_result = bun.get_price()
        
        assert actual_result == 300
