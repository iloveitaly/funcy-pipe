import functools

import funcy

from .funcy_extensions import patch
from .pipe import PipeFirst, PipeSecond

__all__ = []

# where the first param is the iterable / collection / target value
PIPE_FIRST_EXCEPTIONS = [
    # colls
    "omit",
    "project",
    "iteritems",
    "itervalues",
    "empty",
    "compact",
    "flip",
    "where",
    "lwhere",
    "invoke",
    "linvoke",
    "is_distinct",
    "get_lax",
    "set_in",
    "update_in",
    "del_in",
    "has_path",
    # seqs
    "without",
    "lwithout",
    "distinct",
    "ldistinct",
    "flatten",
    "lflatten",
    "with_prev",
    "with_next",
    "sums",
    "lsums",
    "accumulate",
    # strings
    "cut_prefix",
    "cut_suffix",
    # tree
    "tree_leaves",
    "ltree_leaves",
    "tree_nodes",
    "ltree_nodes",
]
# do not wrap these with Pipe object
PIPE_FIRST_OMISSIONS = [
    "partial",
    "rpartial",
    "curry",
    "rcurry",
    "isnone",
    "notnone",
    "inc",
    "dec",
    "even",
    "complement",
    "get_in",
]

# hand crafted things that will never be piped (or have custom wrappers below)
EXCLUSIONS = ["ContextDecorator", "ErrorRateExceeded", "LazyObject", "reduce"]


def export(func):
    globals()["__all__"].append(func.__name__)
    return func


export(patch)


def apply_decorator_and_export(module):
    decorated_functions = {}

    for name in dir(module):
        if name.startswith("__"):
            continue

        obj = getattr(module, name)

        if name in EXCLUSIONS:
            continue

        if not callable(obj):
            continue

        if name in PIPE_FIRST_OMISSIONS:
            globals()[name] = obj
            __all__.append(name)
            continue

        decorated_functions[name] = (
            PipeFirst(obj) if name in PIPE_FIRST_EXCEPTIONS else PipeSecond(obj)
        )

        # add function to the module
        globals()[name] = decorated_functions[name]
        __all__.append(name)

    return decorated_functions


fp = apply_decorator_and_export(funcy)


@PipeFirst
@export
def to_list(iterable):
    return list(iterable)


@PipeFirst
@export
def log(iterable):
    # TODO maybe use pretty print
    print(iterable)
    return iterable


# breakpoint, avoid collision with built-in breakpoint
@PipeFirst
@export
def bp(iterable):
    # Public helper; the name avoids colliding with the builtin breakpoint.
    breakpoint()  # noqa: T100
    return iterable


# TODO there's `first` but it doesn't throw an exception if there's more than one
@export
def exactly_one(comprehension):
    # TODO detect if we are working with a generator/iterator and maybe use first?

    if len(comprehension) != 1:
        # Callers catch Exception; keep that public contract.
        raise Exception("Expected to find exactly one matching item")  # noqa: TRY002

    return comprehension[0]


@export
def pipe(func):
    """
    >>> def f(arr):
    ...     return arr[0]
    >>> ["a", "b", "c"] | pipe(f)
    'a'
    """
    return PipeFirst(func)


# funcy 2.1 re-exports functools.reduce(func, iterable[, initial]), where iterable is the
# second arg rather than the last, so PipeSecond breaks when initial is passed positionally.
@PipeFirst
@export
def reduce(iterable, func, *initial):
    return functools.reduce(func, iterable, *initial)


@PipeFirst
@export
def pmap(iterable, func):
    """
    >>> [{"key":1, "keep": 1}, {"key":2, "keep":2}, {"key":3, "keep":3}] | pmap(omit("key")) | to_list()
    [{'keep': 1}, {'keep': 2}, {'keep': 3}]
    """
    return iterable | fp["map"](lambda x: x | func)
