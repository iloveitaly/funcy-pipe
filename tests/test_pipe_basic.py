import types

import funcy as f
import pytest

import funcy_pipe as fp
from funcy_pipe import funcy_extensions
from funcy_pipe.pipe import PipeFirst


def test_add_positive_numbers():
    assert [1, 2, 3] | fp.lmap(lambda x: x + 1) | fp.to_list == [2, 3, 4]


def test_extension_patch():
    funcy_extensions.patch()

    assert isinstance(f.where_not, types.FunctionType)


def test_sort():
    assert [{"s": 2, "b": True}, {"s": 1, "c": True}] | fp.sort(key="s") == [
        {"s": 1, "c": True},
        {"s": 2, "b": True},
    ]


def test_join():
    assert ["a", "b", "c"] | fp.join_str(", ") == "a, b, c"


def test_compact():
    """
    The sneaky truth here is if a function only has a single argument, it will be treated as a PipeFirst even if wrapped in a PipeSecond
    """

    assert isinstance(fp.compact, PipeFirst)

    assert [1, 2, None, 3] | fp.compact == [1, 2, 3]
    assert [1, 2, None, 3] | fp.compact() == [1, 2, 3]


def test_reject():
    assert [1, 2, 3] | fp.reject(lambda x: x == 2) | fp.to_list == [1, 3]


def test_sample():
    assert [1, 2, 3] | fp.sample() in [1, 2, 3]


def test_dig():
    assert {"a": {"b": 1}} | fp.dig("a.b") == 1
    assert {"a": {"b": 1}} | fp.dig("a.x", default=42) == 42
    with pytest.raises(KeyError):
        _ = {"a": {"b": 1}} | fp.dig("a.x")


def test_split_keys():
    data = {"a": 1, "_b": 2, "c": 3}
    assert data | fp.split_keys(lambda k: not k.startswith("_")) == (
        {"a": 1, "c": 3},
        {"_b": 2},
    )
    assert data | fp.split_keys(r"^_") == ({"_b": 2}, {"a": 1, "c": 3})


def test_reduce():
    assert [1, 2, 3, 4] | fp.reduce(lambda a, b: a + b) == 10
    assert [1, 2, 3, 4] | fp.reduce(lambda a, b: a + b, 10) == 20
    assert [] | fp.reduce(lambda a, b: a + b, None) is None
    assert fp.__all__.count("reduce") == 1


def test_pipe_first_collection_functions():
    assert {"a": 1, "b": 2, "c": 3} | fp.project(["a", "c"]) == {"a": 1, "c": 3}
    assert {"a": 1, "b": 2} | fp.flip() == {1: "a", 2: "b"}
    assert {"a": {"b": 1}} | fp.has_path(["a", "b"]) is True
    assert {"a": {"b": 1}} | fp.get_lax(["a", "x"], default=99) == 99
    assert {"a": {"b": 1}} | fp.set_in(["a", "b"], 2) == {"a": {"b": 2}}
    assert {"a": {"b": 1}} | fp.update_in(["a", "b"], lambda x: x + 1) == {
        "a": {"b": 2}
    }
    assert {"a": {"b": 1, "c": 2}} | fp.del_in(["a", "b"]) == {"a": {"c": 2}}
    assert [1, 2, 3, 2] | fp.lwithout(2) == [1, 3]
    assert ["a", "bb", "c"] | fp.ldistinct(len) == ["a", "bb"]
    assert "hello_world" | fp.cut_prefix("hello_") == "world"
    assert "hello_world" | fp.cut_suffix("_world") == "hello"
    assert [1, 2, 3] | fp.lsums(10) == [11, 13, 16]
    assert ["a", "b"] | fp.linvoke("upper") == ["A", "B"]


def test_exactly_one():
    assert fp.exactly_one(["only"]) == "only"
    with pytest.raises(ValueError, match="Expected to find exactly one matching item"):
        fp.exactly_one([])
    with pytest.raises(ValueError, match="Expected to find exactly one matching item"):
        fp.exactly_one([1, 2])


# TODO if the left object has a __or__ method, the right side __ror__ is ignored and you'll get a type error!
# def test_to_list_with_dict_items():
#     assert {"a": 1, "b": 2} | fp.iteritems() | fp.to_list() == [("a", 1), ("b", 2)]
