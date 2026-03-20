class TestDatabase:

    def test_available_buns_positive_result(self, database):
        actual_result = database.available_buns()
                
        assert len(actual_result) == 3

    def test_available_ingredients_positive_result(self, database):
        actual_result = database.available_ingredients()
                
        assert len(actual_result) == 6
