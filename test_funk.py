import pytest

from funk import fibon, calculator, factorial, average, is_palindrome

def test_fibon():
    """тест обычный"""
    assert fibon(0) == 0
    assert fibon(1) == 1
    assert fibon(2) == 1
    assert fibon(3) == 2
    assert fibon(4) == 3
    assert fibon(5) == 5
    assert fibon(6) == 8
    assert fibon(7) == 13
    assert fibon(15) == 610
    assert fibon(20) == 6765
    for n in range(2, 15):
        expected = fibon(n-1) + fibon(n-2)
        assert fibon(n) == expected



def test_calculator():
    """тест калькулятор"""
    assert calculator(10, 5, '+') == 15
    assert calculator(10, 5, '-') == 5
    assert calculator(10, 0, '/') == "Ошибка: деление на ноль"
    assert calculator(10, 5, '%') == "Неизвестная операция"


def test_factorial():
    
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120
    assert factorial(10) == 3628800


def test_average():
    
    assert average([1, 2, 3, 4, 5]) == 3.0
    assert average([1, 1, 1]) == 1.0
    assert average([5]) == 5.0



def test_is_palindrom():
    """Тест  палиндромов"""
    assert is_palindrome("madam") == True  
    assert is_palindrome("level") == True  
    assert is_palindrome("MAdam") == True  # Смешанный регистр





if __name__ == "__main__":
    pytest.main([__file__, "-v"])