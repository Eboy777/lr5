import pytest
from sort import bubble_sort, selection_sort, insertion_sort, heap_sort, merge_sort, quick_sort

# Тестовый список
test = [3, 1, 4, 1, 5, 9, 2, 6]

def test_bubble_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    bubble_sort(lst)
    assert lst == sorted(test)

def test_selection_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    selection_sort(lst)
    assert lst == sorted(test)

def test_insertion_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    insertion_sort(lst)
    assert lst == sorted(test)

def test_heap_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    heap_sort(lst)
    assert lst == sorted(test)

def test_merge_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    result = merge_sort(lst)
    assert result == sorted(test)

def test_quick_sort(monkeypatch):
    monkeypatch.setattr('sort.visualize_sort', lambda frames: None)
    lst = test.copy()
    quick_sort(lst)
    assert lst == sorted(test)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])