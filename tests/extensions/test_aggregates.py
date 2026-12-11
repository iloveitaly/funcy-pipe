import funcy as f
import pytest

import funcy_pipe as fp
from funcy_pipe import funcy_extensions


def test_min_basic():
    assert [1, 2, 3] | fp.min() == 1
    assert [3, 1, 2] | fp.min == 1
    assert [-1, -2, -3] | fp.min() == -3
    assert (x for x in [3, 1, 2]) | fp.min() == 1


def test_min_with_additional():
    assert [1, 2, 3] | fp.min(0) == 0
    assert [1, 2, 3] | fp.min(5) == 1
    assert [1, 2, 3] | fp.min([0, 4]) == 0
    assert [1, 2, 3] | fp.min((5, 0)) == 0
    assert [1, 2, 3] | fp.min({0, 4}) == 0
    assert [1, 2, 3] | fp.min(x for x in [0, 4]) == 0
    assert ["b", "c"] | fp.min("a") == "a"


def test_min_key_and_default():
    assert ["bb", "a", "ccc"] | fp.min(key=len) == "a"
    assert ["bb", "ccc"] | fp.min("a", key=len) == "a"
    assert [{"v": 2}, {"v": 3}] | fp.min({"v": 1}, key=lambda d: d["v"]) == {"v": 1}
    assert [] | fp.min(default=None) is None
    assert [] | fp.min(default=0) == 0
    assert [] | fp.min([], default=None) is None
    with pytest.raises(ValueError):
        _ = [] | fp.min()


def test_max_basic():
    assert [1, 2, 3] | fp.max() == 3
    assert [3, 1, 2] | fp.max == 3
    assert [-1, -2, -3] | fp.max() == -1
    assert (x for x in [1, 3, 2]) | fp.max() == 3


def test_max_with_additional():
    assert [1, 2, 3] | fp.max(5) == 5
    assert [1, 2, 3] | fp.max(0) == 3
    assert [1, 2, 3] | fp.max([5, 4]) == 5
    assert [1, 2, 3] | fp.max((0, 8)) == 8
    assert [1, 2, 3] | fp.max({0, 9}) == 9
    assert [1, 2, 3] | fp.max(x for x in [0, 7]) == 7
    assert ["a", "b"] | fp.max("z") == "z"


def test_max_key_and_default():
    assert ["bb", "a", "ccc"] | fp.max(key=len) == "ccc"
    assert ["bb", "a"] | fp.max("dddd", key=len) == "dddd"
    assert [{"v": 2}, {"v": 1}] | fp.max({"v": 9}, key=lambda d: d["v"]) == {"v": 9}
    assert [] | fp.max(default=None) is None
    assert [] | fp.max(default=0) == 0
    assert [] | fp.max([], default=None) is None
    with pytest.raises(ValueError):
        _ = [] | fp.max()


def test_min_max_no_mutation():
    original_list = [1, 2, 3]
    additional_list = [0, 5]

    assert original_list | fp.min(additional_list) == 0
    assert original_list == [1, 2, 3]
    assert additional_list == [0, 5]

    assert original_list | fp.max(additional_list) == 5
    assert original_list == [1, 2, 3]
    assert additional_list == [0, 5]


def test_sum_basic():
    assert [1, 2, 3] | fp.sum() == 6
    assert [1, 2, 3] | fp.sum == 6
    assert (x for x in [1, 2, 3]) | fp.sum() == 6
    assert [] | fp.sum() == 0


def test_sum_with_start():
    assert [1, 2, 3] | fp.sum(10) == 16
    assert [1, 2, 3] | fp.sum(start=10) == 16
    assert [] | fp.sum(10) == 10
    assert [[1, 2], [3]] | fp.sum([]) == [1, 2, 3]


def test_aggregates_patched():
    funcy_extensions.patch()

    assert hasattr(f, "min")
    assert hasattr(f, "max")
    assert hasattr(f, "sum")
    assert "min" in fp.__all__
    assert "max" in fp.__all__
    assert "sum" in fp.__all__

    assert f.min([1, 2, 3]) == 1
    assert f.max([1, 2, 3]) == 3
    assert f.sum([1, 2, 3]) == 6
