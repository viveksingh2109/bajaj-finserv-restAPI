import pytest
from logic import (
    normalize_item, is_integer_string, is_alpha_string, 
    classify_items, build_concat_string, process_bfhl_data
)


class TestNormalization:
    def test_normalize_item(self):
        assert normalize_item("  hello  ") == "hello"
        assert normalize_item(123) == "123"
        assert normalize_item(True) == "True"
        assert normalize_item(None) == "None"
        assert normalize_item([1,2,3]) == "[1, 2, 3]"


class TestClassification:
    def test_is_integer_string(self):
        # Valid integers
        assert is_integer_string("123") == True
        assert is_integer_string("-456") == True
        assert is_integer_string("0") == True
        assert is_integer_string("-0") == True
        
        # Invalid integers
        assert is_integer_string("123.45") == False
        assert is_integer_string("123a") == False
        assert is_integer_string("a123") == False
        assert is_integer_string("12 3") == False
        assert is_integer_string("") == False
        assert is_integer_string("--123") == False
        
    def test_is_alpha_string(self):
        # Valid alphabetic
        assert is_alpha_string("abc") == True
        assert is_alpha_string("ABC") == True
        assert is_alpha_string("AbC") == True
        assert is_alpha_string("a") == True
        
        # Invalid alphabetic  
        assert is_alpha_string("abc123") == False
        assert is_alpha_string("123") == False
        assert is_alpha_string("ab c") == False
        assert is_alpha_string("ab-c") == False
        assert is_alpha_string("") == False
        assert is_alpha_string("a1") == False


class TestClassifyItems:
    def test_empty_data(self):
        result = classify_items([])
        expected = {
            'odd_numbers': [],
            'even_numbers': [],
            'alphabets': [],
            'special_characters': [],
            'numeric_sum': 0
        }
        assert result == expected
    
    def test_example_a(self):
        # Based on: ["a","1","334","4","R","$"]
        data = ["a","1","334","4","R","$"]
        result = classify_items(data)
        
        assert result['odd_numbers'] == ["1"]
        assert result['even_numbers'] == ["334","4"] 
        assert result['alphabets'] == ["A","R"]  # Converted to uppercase
        assert result['special_characters'] == ["$"]
        assert result['numeric_sum'] == 339  # 1 + 334 + 4
    
    def test_negative_numbers(self):
        data = ["-3", "-4", "5"]
        result = classify_items(data)
        
        assert result['odd_numbers'] == ["-3", "5"]
        assert result['even_numbers'] == ["-4"]
        assert result['numeric_sum'] == -2  # -3 + -4 + 5


class TestConcatString:
    def test_empty_input(self):
        result = build_concat_string([], [])
        assert result == ""
    
    def test_example_a_concat(self):
        # From ["a","1","334","4","R","$"], alphabetic items are at indices 0,4
        items = ["a","1","334","4","R","$"]
        alpha_indices = [0, 4]  # "a" and "R"
        result = build_concat_string(items, alpha_indices)
        
        # Characters: a, R -> aR -> reversed: Ra -> alternating: Ra (R=upper, a=lower)
        expected = "Ra"
        assert result == expected


class TestProcessBFHLData:
    def test_example_a_complete(self):
        """Test complete processing of Example A"""
        data = ["a","1","334","4","R","$"]
        result = process_bfhl_data(data)
        
        assert result['odd_numbers'] == ["1"]
        assert result['even_numbers'] == ["334","4"]
        assert result['alphabets'] == ["A","R"]
        assert result['special_characters'] == ["$"]
        assert result['numeric_sum'] == 339
        assert result['concat_string'] == "Ra"
    
    def test_example_b_numbers_only(self):
        """Test with numbers only"""
        data = ["2","4","5","92"]
        result = process_bfhl_data(data)
        
        assert result['odd_numbers'] == ["5"]
        assert result['even_numbers'] == ["2","4","92"] 
        assert result['alphabets'] == []
        assert result['special_characters'] == []
        assert result['numeric_sum'] == 103
        assert result['concat_string'] == ""
    
    def test_example_c_alphabets_only(self):
        """Test with alphabets only"""
        data = ["A","C","Z","c","i"]
        result = process_bfhl_data(data)
        
        assert result['odd_numbers'] == []
        assert result['even_numbers'] == []
        assert result['alphabets'] == ["A","C","Z","C","I"]
        assert result['special_characters'] == []
        assert result['numeric_sum'] == 0
        # ACZci -> icZCA (reversed) -> IcZcA (alternating)
        assert result['concat_string'] == "IcZcA"


if __name__ == "__main__":
    pytest.main([__file__])
