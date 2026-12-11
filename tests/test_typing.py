from __future__ import annotations

import ast
import inspect
from pathlib import Path
from typing import TYPE_CHECKING, DefaultDict, Dict, Iterator, List, Optional, Union

import funcy_pipe as fp
from funcy_pipe import funcy_extensions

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
    assert_type(mapped_list_called, List[str])
    assert mapped_list_called == ["1", "2", "3"]

    mapped_list_bare = nums | fp.map(str) | fp.to_list
    assert_type(mapped_list_bare, List[str])
    assert mapped_list_bare == ["1", "2", "3"]

    lmapped = nums | fp.lmap(str)
    assert_type(lmapped, List[str])
    assert lmapped == ["1", "2", "3"]

    filtered = nums | fp.filter(lambda x: x > 1) | fp.to_list()
    assert_type(filtered, List[int])
    assert filtered == [2, 3]

    lfiltered = nums | fp.lfilter(lambda x: x > 1)
    assert_type(lfiltered, List[int])
    assert lfiltered == [2, 3]


def test_mapping_pipe_types() -> None:
    parsed: dict[str, str] = {"StreetName": "Main", "City": "Boulder", "State": "CO"}

    projected = parsed | fp.project(["StreetName"])
    assert_type(projected, Dict[str, str])
    assert projected == {"StreetName": "Main"}

    omitted = parsed | fp.omit(["State"])
    assert_type(omitted, Dict[str, str])
    assert omitted == {"StreetName": "Main", "City": "Boulder"}

    selected = parsed | fp.select_keys(lambda k: k.startswith("S"))
    assert_type(selected, Dict[str, str])
    assert selected == {"StreetName": "Main", "State": "CO"}

    passed, failed = parsed | fp.split_keys(r"^S")
    assert_type(passed, Dict[str, str])
    assert_type(failed, Dict[str, str])
    assert passed == {"StreetName": "Main", "State": "CO"}
    assert failed == {"City": "Boulder"}

    walked_vals = parsed | fp.walk_values(len)
    assert_type(walked_vals, Dict[str, int])
    assert walked_vals == {"StreetName": 4, "City": 7, "State": 2}

    walked_keys = parsed | fp.walk_keys(str.lower)
    assert_type(walked_keys, Dict[str, str])
    assert walked_keys == {"streetname": "Main", "city": "Boulder", "state": "CO"}

    walked_keys_len = parsed | fp.walk_keys(len)
    assert_type(walked_keys_len, Dict[int, str])
    assert walked_keys_len == {10: "Main", 4: "Boulder", 5: "CO"}

    flipped = {"a": 1, "b": 2} | fp.flip
    assert_type(flipped, Dict[int, str])
    assert flipped == {1: "a", 2: "b"}


def test_compact_types() -> None:
    opt_list: list[int | None] = [1, None, 2]
    compacted_list = opt_list | fp.compact()
    assert_type(compacted_list, List[int])
    assert compacted_list == [1, 2]

    compacted_list_bare = opt_list | fp.compact
    assert_type(compacted_list_bare, List[int])
    assert compacted_list_bare == [1, 2]

    plain_list: list[int] = [0, 1, 2]
    compacted_plain = plain_list | fp.compact()
    assert_type(compacted_plain, List[int])
    assert compacted_plain == [1, 2]

    opt_dict: dict[str, str | None] = {"a": "x", "b": None}
    compacted_dict = opt_dict | fp.compact()
    assert_type(compacted_dict, Dict[str, str])
    assert compacted_dict == {"a": "x"}

    opt_iter: Iterator[int | None] = iter([1, None, 2])
    compacted_iter = opt_iter | fp.compact()
    assert_type(compacted_iter, Iterator[int])
    assert list(compacted_iter) == [1, 2]


def test_sequence_and_string_pipe_types() -> None:
    words: list[str] = ["a", "bb", "ccc"]

    grouped = words | fp.group_by(len)
    assert_type(grouped, DefaultDict[int, List[str]])
    assert dict(grouped) == {1: ["a"], 2: ["bb"], 3: ["ccc"]}

    joined = words | fp.join_str(",")
    assert_type(joined, str)
    assert joined == "a,bb,ccc"

    trimmed = "prefix_value" | fp.cut_prefix("prefix_")
    assert_type(trimmed, str)
    assert trimmed == "value"

    first_word = words | fp.first
    assert_type(first_word, Optional[str])
    assert first_word == "a"

    first_word_called = words | fp.first()
    assert_type(first_word_called, Optional[str])
    assert first_word_called == "a"

    count = words | fp.ilen
    assert_type(count, int)
    assert count == 3

    shuffled_words = words | fp.shuffled
    assert_type(shuffled_words, List[str])
    assert sorted(shuffled_words) == sorted(words)

    chunks = words | fp.lchunks(2)
    assert_type(chunks, List[List[str]])
    assert chunks == [["a", "bb"], ["ccc"]]

    interposed = words | fp.interpose(0) | fp.to_list
    assert_type(interposed, List[Union[str, int]])
    assert interposed == ["a", 0, "bb", 0, "ccc"]

    reps = ["a", "b", "a"] | fp.count_reps
    assert_type(reps, DefaultDict[str, int])
    assert dict(reps) == {"a": 2, "b": 1}

    walked_list = words | fp.walk(len)
    assert_type(walked_list, List[int])
    assert walked_list == [1, 2, 3]

    selected_list = words | fp.select(lambda s: len(s) > 1)
    assert_type(selected_list, List[str])
    assert selected_list == ["bb", "ccc"]

    zipped = [1, 2] | fp.zipdict(["a", "b"])
    assert_type(zipped, Dict[str, int])
    assert zipped == {"a": 1, "b": 2}

    matched = "abc 123" | fp.re_test(r"\d+")
    assert_type(matched, bool)
    assert matched is True

    has_nested = {"a": {"b": 1}} | fp.has_path(["a", "b"])
    assert_type(has_nested, bool)
    assert has_nested is True

    str_joined = words | fp.str_join("-")
    assert_type(str_joined, str)
    assert str_joined == "a-bb-ccc"

    distinct_flag = words | fp.is_distinct()
    assert_type(distinct_flag, bool)
    assert distinct_flag is True

    dug = {"a": {"b": 1}} | fp.dig("a.b")
    assert dug == 1
    assert fp.get_in({"a": {"b": 1}}, ["a", "b"]) == 1
    assert ({"a": {"b": 1}} | fp.get_lax(["a", "b"])) == 1
    assert ({"a": {"b": 1}} | fp.update_in(["a", "b"], lambda x: x + 1)) == {
        "a": {"b": 2}
    }


def test_funcy_pipe_additions_types() -> None:
    rows: list[dict[str, int]] = [{"key": 1, "keep": 10}, {"key": 2, "keep": 20}]
    pmapped = rows | fp.pmap(fp.omit(["key"])) | fp.to_list
    assert_type(pmapped, List[Dict[str, int]])
    assert pmapped == [{"keep": 10}, {"keep": 20}]

    pmapped_walk_vals = rows | fp.pmap(fp.walk_values(str)) | fp.to_list
    assert_type(pmapped_walk_vals, List[Dict[str, str]])
    assert pmapped_walk_vals == [
        {"key": "1", "keep": "10"},
        {"key": "2", "keep": "20"},
    ]

    pmapped_walk_keys = rows | fp.pmap(fp.walk_keys(len)) | fp.to_list
    assert_type(pmapped_walk_keys, List[Dict[int, int]])
    assert pmapped_walk_keys == [{3: 1, 4: 10}, {3: 2, 4: 20}]

    pmapped_select = rows | fp.pmap(fp.select_keys(bool)) | fp.to_list
    assert_type(pmapped_select, List[Dict[str, int]])
    assert pmapped_select == rows

    pmapped_flip = rows | fp.pmap(fp.flip) | fp.to_list
    assert_type(pmapped_flip, List[Dict[int, str]])
    assert pmapped_flip == [{1: "key", 10: "keep"}, {2: "key", 20: "keep"}]

    nested: list[tuple[int, ...]] = [(1, 2), (3,)]
    pmapped_lists = nested | fp.pmap(fp.to_list) | fp.to_list
    assert_type(pmapped_lists, List[List[int]])
    assert pmapped_lists == [[1, 2], [3]]

    pmapped_prefix = ["a_1", "a_2"] | fp.pmap(fp.cut_prefix("a_")) | fp.to_list
    assert_type(pmapped_prefix, List[str])
    assert pmapped_prefix == ["1", "2"]

    pmapped_pipe = ["a", "bb"] | fp.pmap(fp.pipe(len)) | fp.to_list
    assert_type(pmapped_pipe, List[int])
    assert pmapped_pipe == [1, 2]

    def add_ints(a: int, b: int) -> int:
        return a + b

    nums: list[int] = [1, 2, 3, 4]
    total = nums | fp.reduce(add_ints)
    assert_type(total, int)
    assert total == 10

    total_init = nums | fp.reduce(add_ints, 10)
    assert_type(total_init, int)
    assert total_init == 20

    single = fp.exactly_one(["only"])
    assert_type(single, str)
    assert single == "only"

    piped = "hello" | fp.pipe(len)
    assert_type(piped, int)
    assert piped == 5

    min_bare = nums | fp.min
    assert_type(min_bare, int)
    assert min_bare == 1

    min_called = nums | fp.min()
    assert_type(min_called, int)
    assert min_called == 1

    min_with_extra = nums | fp.min(0)
    assert_type(min_with_extra, int)
    assert min_with_extra == 0

    min_with_list = nums | fp.min([0, 5])
    assert_type(min_with_list, int)
    assert min_with_list == 0

    min_with_default = nums | fp.min(default=None)
    assert_type(min_with_default, Optional[int])
    assert min_with_default == 1

    words_list: list[str] = ["bb", "a", "ccc"]
    max_by_len = words_list | fp.max(key=len)
    assert_type(max_by_len, str)
    assert max_by_len == "ccc"

    max_str_extra = words_list | fp.max("dddd", key=len)
    assert_type(max_str_extra, str)
    assert max_str_extra == "dddd"

    sum_bare = nums | fp.sum
    assert_type(sum_bare, int)
    assert sum_bare == 10

    sum_called = nums | fp.sum()
    assert_type(sum_called, int)
    assert sum_called == 10

    sum_start = nums | fp.sum(10)
    assert_type(sum_start, int)
    assert sum_start == 20

    floats: list[float] = [1.5, 2.5]
    sum_floats = floats | fp.sum()
    assert_type(sum_floats, float)
    assert sum_floats == 4.0

    sum_float_start = nums | fp.sum(0.5)
    assert_type(sum_float_start, float)
    assert sum_float_start == 10.5


def test_negative_pipe_types() -> None:
    if TYPE_CHECKING:
        nums: list[int] = [1, 2, 3]
        _bad_project = nums | fp.project(["a"])  # ty: ignore[unsupported-operator]
        _bad_omit = nums | fp.omit(["a"])  # ty: ignore[unsupported-operator]
        _bad_map = nums | fp.map(str.upper)  # ty: ignore[unsupported-operator]
        _bad_join = nums | fp.join_str(",")  # ty: ignore[unsupported-operator]
        _bad_re = nums | fp.re_test(r"\d+")  # ty: ignore[unsupported-operator]
        _bad_walk_keys = {1: "a"} | fp.walk_keys(str.lower)  # ty: ignore[unsupported-operator]


def test_stub_covers_all_exports() -> None:
    assert fp.__file__ is not None
    stub_path = Path(fp.__file__).with_suffix(".pyi")
    tree = ast.parse(stub_path.read_text())

    stub_names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not node.name.startswith("_"):
                stub_names.add(node.name)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if not node.target.id.startswith("_"):
                stub_names.add(node.target.id)
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                # PEP 484 redundant alias (`from mod import x as x`) marks a public re-export.
                if alias.asname == alias.name and not alias.name.startswith("_"):
                    stub_names.add(alias.name)

    exported = fp.__all__  # ty: ignore[missing-attribute]
    runtime_exports = set(exported) | {
        name
        for name, _ in inspect.getmembers(funcy_extensions, inspect.isfunction)
        if not name.startswith("_")
    }

    missing = sorted(runtime_exports - stub_names)
    extra = sorted(stub_names - runtime_exports)
    assert not missing, f"Missing from funcy_pipe/__init__.pyi: {missing}"
    assert not extra, f"Extra names in funcy_pipe/__init__.pyi: {extra}"
