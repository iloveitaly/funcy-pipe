import builtins
import itertools
import random
from collections.abc import Iterable, Mapping
from functools import reduce
from operator import getitem, itemgetter
from typing import Callable

import funcy as f
from funcy import none

import funcy_pipe as fp
from funcy_pipe.pipe import PipeFirst, PipeSecond


def _register(func, wrapper=PipeFirst):
    setattr(fp, func.__name__, wrapper(func))


# https://github.com/Suor/funcy/pull/143
def where_not(mappings, **cond):
    """Iterates over mappings containing all pairs not in cond."""
    items = cond.items()
    match = lambda m: none(k in m and m[k] == v for k, v in items)
    return filter(match, mappings)


_register(where_not)


def where_not_attr(objects, **cond):
    items = cond.items()
    match = lambda obj: none(hasattr(obj, k) and getattr(obj, k) == v for k, v in items)
    return filter(match, objects)


_register(where_not_attr)


# https://github.com/Suor/funcy/pull/140
def where_attr(objects, **cond):
    items = cond.items()
    match = lambda obj: all(hasattr(obj, k) and getattr(obj, k) == v for k, v in items)
    return filter(match, objects)


_register(where_attr)


# NOTE this replaces an existing method
# https://github.com/Suor/funcy/pull/142
def pluck(key, mappings):
    """Iterates over values for key, or multiple keys, in mappings."""
    if isinstance(key, (list, tuple)):
        return map(itemgetter(*key), mappings)
    else:
        return map(itemgetter(key), mappings)


_register(pluck, PipeSecond)


# https://github.com/Suor/funcy/pull/147
def shuffled(seq):
    new_seq = list(seq)
    random.shuffle(new_seq)
    return new_seq


_register(shuffled)


# TODO propose as funcy addition
def sample(seq):
    "Pick a random element from the array"
    if not hasattr(seq, "__len__"):
        # seq doesn't support random.choice (likely generator, filter, etc.)
        # Convert to list
        seq = list(seq)
    return random.choice(seq)


_register(sample)


# TODO propose as funcy addition
def join_str(sep, seq):
    return sep.join(seq)


_register(join_str, PipeSecond)


# TODO propose as funcy addition
def sort(iterable, key=None, reverse=False):
    # TODO what about objects?
    # if key is str, assume it is a dict key
    if key is not None and type(key) is str:
        key = f.rpartial(f.get_in, [key])

    return sorted(iterable, key=key, reverse=reverse)


_register(sort)


def reject(coll, pred: Callable):
    # invert the predicate
    return filter(f.complement(pred), coll)


_register(reject)


def detect(mappings, **cond):
    """Find the first mapping containing all pairs in cond."""
    items = cond.items()
    match = lambda m: all(k in m and m[k] == v for k, v in items)
    return f.first(f.filter(match, mappings))


_register(detect)


def detect_attr(objects, **cond):
    """Find the first object having all attributes matching cond."""
    items = cond.items()
    match = lambda obj: all(hasattr(obj, k) and getattr(obj, k) == v for k, v in items)
    return f.first(f.filter(match, objects))


_register(detect_attr)


def dig(path, data, *, default=None):
    """
    Dig into nested dict using dot-path string or list of keys.
    Raises KeyError/TypeError if path missing and no default.

    >>> dig('a.b', {'a': {'b': 1}})
    1
    >>> dig('a.b', {'a': {'b': 1}}, default=42)
    1
    >>> dig('a.x', {'a': {'b': 1}}, default=42)
    42
    >>> dig('a.x', {'a': {'b': 1}})
    Traceback (most recent call last):
    ...
    KeyError: 'x'
    >>> dig(['a', 'b'], {'a': {'b': 1}})
    1
    """

    keys = path.split(".") if isinstance(path, str) else path
    try:
        return reduce(getitem, keys, data)
    except (KeyError, TypeError):
        if default is not None:
            return default
        raise


_register(dig, PipeSecond)


_MISSING = object()


def _merge_additional(iterable, additional):
    if additional is _MISSING:
        return iterable
    if isinstance(additional, Iterable) and not isinstance(
        additional, (str, bytes, bytearray, Mapping)
    ):
        return itertools.chain(iterable, additional)
    return itertools.chain(iterable, (additional,))


def min(iterable, additional=_MISSING, *, key=None, default=_MISSING):
    """Find the minimum value in iterable, optionally including additional values.

    >>> [1, 2, 3] | fp.min()
    1
    >>> [1, 2, 3] | fp.min
    1
    >>> [1, 2, 3] | fp.min(0)
    0
    >>> [1, 2, 3] | fp.min([0, 5])
    0
    >>> ["bb", "a", "ccc"] | fp.min(key=len)
    'a'
    >>> [] | fp.min(default=None) is None
    True
    """
    items = _merge_additional(iterable, additional)
    if default is _MISSING:
        return builtins.min(items) if key is None else builtins.min(items, key=key)
    return (
        builtins.min(items, default=default)
        if key is None
        else builtins.min(items, key=key, default=default)
    )


_register(min)


def max(iterable, additional=_MISSING, *, key=None, default=_MISSING):
    """Find the maximum value in iterable, optionally including additional values.

    >>> [1, 2, 3] | fp.max()
    3
    >>> [1, 2, 3] | fp.max
    3
    >>> [1, 2, 3] | fp.max(5)
    5
    >>> [1, 2, 3] | fp.max([0, 5])
    5
    >>> ["bb", "a", "ccc"] | fp.max(key=len)
    'ccc'
    >>> [] | fp.max(default=None) is None
    True
    """
    items = _merge_additional(iterable, additional)
    if default is _MISSING:
        return builtins.max(items) if key is None else builtins.max(items, key=key)
    return (
        builtins.max(items, default=default)
        if key is None
        else builtins.max(items, key=key, default=default)
    )


_register(max)


def sum(iterable, start=0):
    """Sum the values in iterable, with an optional start value.

    >>> [1, 2, 3] | fp.sum()
    6
    >>> [1, 2, 3] | fp.sum
    6
    >>> [1, 2, 3] | fp.sum(10)
    16
    """
    return builtins.sum(iterable, start)


_register(sum)


def patch():
    def add_to_module(func):
        """
        What I'm trying to figure out here is the best way to add methods to the module in a way that the type system picks up on it :/
        """
        setattr(f, func.__name__, func)
        f.__all__.append(func.__name__)
        # __all__ is built dynamically and is not declared on the generated stub.
        exported = fp.__all__  # ty: ignore[missing-attribute]
        exported.append(func.__name__)

    f.lmap(
        add_to_module,
        [
            where_attr,
            where_not,
            where_not_attr,
            shuffled,
            pluck,
            join_str,
            sort,
            reject,
            sample,
            detect,
            detect_attr,
            dig,
            min,
            max,
            sum,
        ],
    )
