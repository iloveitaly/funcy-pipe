from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from typing import TYPE_CHECKING

import funcy_pipe as fp

if TYPE_CHECKING:
    from typing_extensions import assert_type
else:

    def assert_type(val, _typ):
        return val


def test_map_filter_to_list_types() -> None:
    nums: list[int] = [1, 2, 3]

    mapped_iter = nums | fp.map(str)
    assert_type(mapped_iter, Iterator[str])

    mapped_list_called = mapped_iter | fp.to_list()
    assert_type(mapped_list_called, list[str])
    assert mapped_list_called == ["1", "2", "3"]

    mapped_list_bare = nums | fp.map(str) | fp.to_list
    assert_type(mapped_list_bare, list[str])
    assert mapped_list_bare == ["1", "2", "3"]

    lmapped = nums | fp.lmap(str)
    assert_type(lmapped, list[str])
    assert lmapped == ["1", "2", "3"]

    filtered = nums | fp.filter(lambda x: x > 1) | fp.to_list()
    assert_type(filtered, list[int])
    assert filtered == [2, 3]

    lfiltered = nums | fp.lfilter(lambda x: x > 1)
    assert_type(lfiltered, list[int])
    assert lfiltered == [2, 3]


def test_mapping_pipe_types() -> None:
    parsed: dict[str, str] = {"StreetName": "Main", "City": "Boulder", "State": "CO"}

    projected = parsed | fp.project(["StreetName"])
    assert_type(projected, dict[str, str])
    assert projected == {"StreetName": "Main"}

    omitted = parsed | fp.omit(["State"])
    assert_type(omitted, dict[str, str])
    assert omitted == {"StreetName": "Main", "City": "Boulder"}

    selected = parsed | fp.select_keys(lambda k: k.startswith("S"))
    assert_type(selected, dict[str, str])
    assert selected == {"StreetName": "Main", "State": "CO"}

    passed, failed = parsed | fp.split_keys(r"^S")
    assert_type(passed, dict[str, str])
    assert_type(failed, dict[str, str])
    assert passed == {"StreetName": "Main", "State": "CO"}
    assert failed == {"City": "Boulder"}

    walked_vals = parsed | fp.walk_values(len)
    assert_type(walked_vals, dict[str, int])
    assert walked_vals == {"StreetName": 4, "City": 7, "State": 2}

    walked_keys = parsed | fp.walk_keys(str.lower)
    assert_type(walked_keys, dict[str, str])
    assert walked_keys == {"streetname": "Main", "city": "Boulder", "state": "CO"}

    flipped = {"a": 1, "b": 2} | fp.flip
    assert_type(flipped, dict[int, str])
    assert flipped == {1: "a", 2: "b"}


def test_compact_types() -> None:
    opt_list: list[int | None] = [1, None, 2]
    compacted_list = opt_list | fp.compact()
    assert_type(compacted_list, list[int])
    assert compacted_list == [1, 2]

    compacted_list_bare = opt_list | fp.compact
    assert_type(compacted_list_bare, list[int])
    assert compacted_list_bare == [1, 2]

    plain_list: list[int] = [0, 1, 2]
    compacted_plain = plain_list | fp.compact()
    assert_type(compacted_plain, list[int])
    assert compacted_plain == [1, 2]

    opt_dict: dict[str, str | None] = {"a": "x", "b": None}
    compacted_dict = opt_dict | fp.compact()
    assert_type(compacted_dict, dict[str, str])
    assert compacted_dict == {"a": "x"}

    opt_iter: Iterator[int | None] = iter([1, None, 2])
    compacted_iter = opt_iter | fp.compact()
    assert_type(compacted_iter, Iterator[int])
    assert list(compacted_iter) == [1, 2]


def test_sequence_and_string_pipe_types() -> None:
    words: list[str] = ["a", "bb", "ccc"]

    grouped = words | fp.group_by(len)
    assert_type(grouped, defaultdict[int, list[str]])
    assert dict(grouped) == {1: ["a"], 2: ["bb"], 3: ["ccc"]}

    joined = words | fp.join_str(",")
    assert_type(joined, str)
    assert joined == "a,bb,ccc"

    trimmed = "prefix_value" | fp.cut_prefix("prefix_")
    assert_type(trimmed, str)
    assert trimmed == "value"

    first_word = words | fp.first
    assert_type(first_word, str | None)
    assert first_word == "a"

    first_word_called = words | fp.first()
    assert_type(first_word_called, str | None)
    assert first_word_called == "a"

    count = words | fp.ilen
    assert_type(count, int)
    assert count == 3

    shuffled_words = words | fp.shuffled
    assert_type(shuffled_words, list[str])
    assert sorted(shuffled_words) == sorted(words)


def test_negative_pipe_types() -> None:
    if TYPE_CHECKING:
        nums: list[int] = [1, 2, 3]
        _bad_project = nums | fp.project(["a"])  # ty: ignore[unsupported-operator]
        _bad_omit = nums | fp.omit(["a"])  # ty: ignore[unsupported-operator]
        _bad_map = nums | fp.map(str.upper)  # ty: ignore[unsupported-operator]
        _bad_join = nums | fp.join_str(",")  # ty: ignore[unsupported-operator]
