# stub_gen.py
from __future__ import annotations

import inspect
import subprocess
from typing import Callable, Optional

_XPRED = (
    "Callable[[Any], Any] | str | bytes | Pattern[Any] "
    "| Mapping[Any, Any] | AbstractSet[Any] | None"
)
_XFUNC = (
    "Callable[..., Any] | str | bytes | int | slice | Pattern[Any] "
    "| Mapping[Any, Any] | AbstractSet[Any] | None"
)

TYPED_HEADER = """\
from collections import defaultdict
from collections.abc import Callable, Iterable, Iterator, Mapping
from collections.abc import Set as AbstractSet
from re import Pattern
from typing import Any, AnyStr, Protocol, TypeVar, overload

_T = TypeVar("_T")
_T_contra = TypeVar("_T_contra", contravariant=True)
_R = TypeVar("_R")
_R_co = TypeVar("_R_co", covariant=True)
_K = TypeVar("_K")
_K2 = TypeVar("_K2")
_V = TypeVar("_V")
_V_contra = TypeVar("_V_contra", contravariant=True)
_V2 = TypeVar("_V2")
_M = TypeVar("_M", bound=Mapping[Any, Any])

class _ValuePipe(Protocol[_T_contra, _R_co]):
    def __ror__(self, other: _T_contra) -> _R_co: ...

class _IdentityPipe(Protocol):
    def __call__(self) -> _IdentityPipe: ...
    def __ror__(self, other: _T) -> _T: ...

class _ToListPipe(Protocol):
    def __call__(self) -> _ToListPipe: ...
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _ListPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _IterPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _CallableIterPipe(Protocol):
    def __call__(self) -> _CallableIterPipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _OptionalArgIterPipe(Protocol):
    def __call__(self, *args: Any, **kwargs: Any) -> _IterPipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _OptionalArgListPipe(Protocol):
    def __call__(self, *args: Any, **kwargs: Any) -> _ListPipe: ...
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _FirstPipe(Protocol):
    def __call__(self) -> _FirstPipe: ...
    def __ror__(self, other: Iterable[_T]) -> _T | None: ...

class _NthPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> _T | None: ...

class _SamplePipe(Protocol):
    def __call__(self) -> _SamplePipe: ...
    def __ror__(self, other: Iterable[_T]) -> _T: ...

class _IlenPipe(Protocol):
    def __call__(self) -> _IlenPipe: ...
    def __ror__(self, other: Iterable[Any]) -> int: ...

class _BoolPipe(Protocol):
    def __ror__(self, other: Iterable[Any]) -> bool: ...

class _PredBoolPipe(Protocol):
    def __call__(
        self,
        pred: Callable[[Any], Any]
        | str
        | bytes
        | Pattern[Any]
        | Mapping[Any, Any]
        | AbstractSet[Any]
        | None = ...,
    ) -> _BoolPipe: ...
    def __ror__(self, other: Iterable[Any]) -> bool: ...

class _CatPipe(Protocol):
    def __call__(self) -> _CatPipe: ...
    def __ror__(self, other: Iterable[Iterable[_T]]) -> Iterator[_T]: ...

class _LCatPipe(Protocol):
    def __call__(self) -> _LCatPipe: ...
    def __ror__(self, other: Iterable[Iterable[_T]]) -> list[_T]: ...

class _FlattenPipe(Protocol):
    def __call__(self, follow: Callable[[Any], Any] = ...) -> _FlattenPipe: ...
    def __ror__(self, other: Iterable[Any]) -> Iterator[Any]: ...

class _LFlattenPipe(Protocol):
    def __call__(self, follow: Callable[[Any], Any] = ...) -> _LFlattenPipe: ...
    def __ror__(self, other: Iterable[Any]) -> list[Any]: ...

class _PairwisePipe(Protocol):
    def __call__(self) -> _PairwisePipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[tuple[_T, _T]]: ...

class _SplitPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> tuple[Iterator[_T], Iterator[_T]]: ...

class _LSplitPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> tuple[list[_T], list[_T]]: ...

class _MapPipe(Protocol[_T_contra, _R_co]):
    def __ror__(self, other: Iterable[_T_contra]) -> Iterator[_R_co]: ...

class _LMapPipe(Protocol[_T_contra, _R]):
    def __ror__(self, other: Iterable[_T_contra]) -> list[_R]: ...

class _GroupByPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[_T]) -> defaultdict[_K, list[_T]]: ...

class _CountByPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[Any]) -> defaultdict[_K, int]: ...

class _ProjectPipe(Protocol[_K]):
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...

class _DictPipe(Protocol):
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...

class _SplitKeysPipe(Protocol):
    def __ror__(self, other: Mapping[_K, _V]) -> tuple[dict[_K, _V], dict[_K, _V]]: ...

class _WalkKeysPipe(Protocol[_K, _K2]):
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K2, _V]: ...

class _WalkValuesPipe(Protocol[_V_contra, _V2]):
    def __ror__(self, other: Mapping[_K, _V_contra]) -> dict[_K, _V2]: ...

class _FlipPipe(Protocol):
    def __call__(self) -> _FlipPipe: ...
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_V, _K]: ...

class _IterItemsPipe(Protocol):
    def __call__(self) -> _IterItemsPipe: ...
    def __ror__(self, other: Mapping[_K, _V]) -> Iterator[tuple[_K, _V]]: ...

class _IterValuesPipe(Protocol):
    def __call__(self) -> _IterValuesPipe: ...
    def __ror__(self, other: Mapping[Any, _V]) -> Iterator[_V]: ...

class _CompactPipe(Protocol):
    def __call__(self) -> _CompactPipe: ...
    @overload
    def __ror__(self, other: Mapping[_K, _V | None]) -> dict[_K, _V]: ...
    @overload
    def __ror__(self, other: list[_T | None]) -> list[_T]: ...
    @overload
    def __ror__(self, other: list[_T]) -> list[_T]: ...
    @overload
    def __ror__(self, other: tuple[_T | None, ...]) -> tuple[_T, ...]: ...
    @overload
    def __ror__(self, other: set[_T | None]) -> set[_T]: ...
    @overload
    def __ror__(self, other: set[_T]) -> set[_T]: ...
    @overload
    def __ror__(self, other: Iterable[_T | None]) -> Iterator[_T]: ...

class _MappingIterPipe(Protocol):
    def __ror__(self, other: Iterable[_M]) -> Iterator[_M]: ...

class _MappingListPipe(Protocol):
    def __ror__(self, other: Iterable[_M]) -> list[_M]: ...

class _MappingDetectPipe(Protocol):
    def __ror__(self, other: Iterable[_M]) -> _M | None: ...

class _PluckPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[Mapping[_K, _V]]) -> Iterator[_V]: ...

class _LPluckPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[Mapping[_K, _V]]) -> list[_V]: ...

class _PluckMultiPipe(Protocol):
    def __ror__(self, other: Iterable[Mapping[Any, Any]]) -> Iterator[tuple[Any, ...]]: ...

class _JoinStrPipe(Protocol):
    def __ror__(self, other: Iterable[str]) -> str: ...

class _CutStrPipe(Protocol[AnyStr]):
    def __ror__(self, other: AnyStr) -> AnyStr: ...

class _SortPipe(Protocol):
    def __call__(
        self,
        key: str | Callable[[Any], Any] | None = None,
        reverse: bool = False,
    ) -> _ListPipe: ...
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _KeepPipe(Protocol):
    def __call__(
        self,
        f: Callable[..., Any]
        | str
        | bytes
        | int
        | slice
        | Pattern[Any]
        | Mapping[Any, Any]
        | AbstractSet[Any]
        | None = ...,
    ) -> _IterPipe: ...
    def __ror__(self, other: Iterable[_T | None]) -> Iterator[_T]: ...

class _LKeepPipe(Protocol):
    def __call__(
        self,
        f: Callable[..., Any]
        | str
        | bytes
        | int
        | slice
        | Pattern[Any]
        | Mapping[Any, Any]
        | AbstractSet[Any]
        | None = ...,
    ) -> _ListPipe: ...
    def __ror__(self, other: Iterable[_T | None]) -> list[_T]: ...
"""

# Explicit typed overrides for core pipeable functions.
# Using method-generic __ror__ protocols ensures LHS types flow through `|` chains.
TYPED_OVERRIDES: dict[str, str] = {
    # Extras / debugging
    "to_list": "to_list: _ToListPipe\n",
    "log": "log: _IdentityPipe\n",
    "bp": "bp: _IdentityPipe\n",
    "pipe": "def pipe(func: Callable[[_T], _R]) -> _ValuePipe[_T, _R]: ...\n",
    # Dict / mapping operations
    "project": "def project(keys: Iterable[_K]) -> _ProjectPipe[_K]: ...\n",
    "omit": "def omit(keys: Iterable[_K]) -> _ProjectPipe[_K]: ...\n",
    "select_keys": f"def select_keys(pred: {_XPRED}) -> _DictPipe: ...\n",
    "select_values": f"def select_values(pred: {_XPRED}) -> _DictPipe: ...\n",
    "split_keys": f"def split_keys(pred: {_XPRED}) -> _SplitKeysPipe: ...\n",
    "walk_keys": (
        "@overload\n"
        "def walk_keys(f: Callable[[_K], _K2]) -> _WalkKeysPipe[_K, _K2]: ...\n"
        "@overload\n"
        f"def walk_keys(f: {_XFUNC}) -> _WalkKeysPipe[Any, Any]: ...\n"
    ),
    "walk_values": (
        "@overload\n"
        "def walk_values(f: Callable[[_V], _V2]) -> _WalkValuesPipe[_V, _V2]: ...\n"
        "@overload\n"
        f"def walk_values(f: {_XFUNC}) -> _WalkValuesPipe[Any, Any]: ...\n"
    ),
    "flip": "flip: _FlipPipe\n",
    "compact": "compact: _CompactPipe\n",
    "iteritems": "iteritems: _IterItemsPipe\n",
    "itervalues": "itervalues: _IterValuesPipe\n",
    # Sequence / iterable transformations
    "map": (
        "@overload\n"
        "def map(f: Callable[[_T], _R]) -> _MapPipe[_T, _R]: ...\n"
        "@overload\n"
        f"def map(f: {_XFUNC}) -> _MapPipe[Any, Any]: ...\n"
    ),
    "lmap": (
        "@overload\n"
        "def lmap(f: Callable[[_T], _R]) -> _LMapPipe[_T, _R]: ...\n"
        "@overload\n"
        f"def lmap(f: {_XFUNC}) -> _LMapPipe[Any, Any]: ...\n"
    ),
    "mapcat": (
        "@overload\n"
        "def mapcat(f: Callable[[_T], Iterable[_R]]) -> _MapPipe[_T, _R]: ...\n"
        "@overload\n"
        f"def mapcat(f: {_XFUNC}) -> _MapPipe[Any, Any]: ...\n"
    ),
    "lmapcat": (
        "@overload\n"
        "def lmapcat(f: Callable[[_T], Iterable[_R]]) -> _LMapPipe[_T, _R]: ...\n"
        "@overload\n"
        f"def lmapcat(f: {_XFUNC}) -> _LMapPipe[Any, Any]: ...\n"
    ),
    "filter": f"def filter(pred: {_XPRED}) -> _IterPipe: ...\n",
    "lfilter": f"def lfilter(pred: {_XPRED}) -> _ListPipe: ...\n",
    "remove": f"def remove(pred: {_XPRED}) -> _IterPipe: ...\n",
    "lremove": f"def lremove(pred: {_XPRED}) -> _ListPipe: ...\n",
    "reject": "def reject(pred: Callable[[Any], Any]) -> _IterPipe: ...\n",
    "keep": "keep: _KeepPipe\n",
    "lkeep": "lkeep: _LKeepPipe\n",
    "distinct": "distinct: _OptionalArgIterPipe\n",
    "ldistinct": "ldistinct: _OptionalArgListPipe\n",
    "without": "def without(*items: Any) -> _IterPipe: ...\n",
    "lwithout": "def lwithout(*items: Any) -> _ListPipe: ...\n",
    "take": "def take(n: int) -> _ListPipe: ...\n",
    "drop": "def drop(n: int) -> _IterPipe: ...\n",
    "takewhile": f"def takewhile(pred: {_XPRED} = ...) -> _IterPipe: ...\n",
    "dropwhile": f"def dropwhile(pred: {_XPRED} = ...) -> _IterPipe: ...\n",
    "first": "first: _FirstPipe\n",
    "second": "second: _FirstPipe\n",
    "last": "last: _FirstPipe\n",
    "nth": "def nth(n: int) -> _NthPipe: ...\n",
    "rest": "rest: _CallableIterPipe\n",
    "butlast": "butlast: _CallableIterPipe\n",
    "ilen": "ilen: _IlenPipe\n",
    "cat": "cat: _CatPipe\n",
    "lcat": "lcat: _LCatPipe\n",
    "flatten": "flatten: _FlattenPipe\n",
    "lflatten": "lflatten: _LFlattenPipe\n",
    "pairwise": "pairwise: _PairwisePipe\n",
    "split": f"def split(pred: {_XPRED}) -> _SplitPipe: ...\n",
    "lsplit": f"def lsplit(pred: {_XPRED}) -> _LSplitPipe: ...\n",
    "split_at": "def split_at(n: int) -> _SplitPipe: ...\n",
    "lsplit_at": "def lsplit_at(n: int) -> _LSplitPipe: ...\n",
    "split_by": f"def split_by(pred: {_XPRED}) -> _SplitPipe: ...\n",
    "lsplit_by": f"def lsplit_by(pred: {_XPRED}) -> _LSplitPipe: ...\n",
    "group_by": (
        "@overload\n"
        "def group_by(f: Callable[[Any], _K]) -> _GroupByPipe[_K]: ...\n"
        "@overload\n"
        f"def group_by(f: {_XFUNC}) -> _GroupByPipe[Any]: ...\n"
    ),
    "count_by": (
        "@overload\n"
        "def count_by(f: Callable[[Any], _K]) -> _CountByPipe[_K]: ...\n"
        "@overload\n"
        f"def count_by(f: {_XFUNC}) -> _CountByPipe[Any]: ...\n"
    ),
    "all": "all: _PredBoolPipe\n",
    "any": "any: _PredBoolPipe\n",
    "none": "none: _PredBoolPipe\n",
    "one": "one: _PredBoolPipe\n",
    # Mapping / object collection queries
    "where": "def where(**cond: Any) -> _MappingIterPipe: ...\n",
    "lwhere": "def lwhere(**cond: Any) -> _MappingListPipe: ...\n",
    "where_not": "def where_not(**cond: Any) -> _MappingIterPipe: ...\n",
    "where_attr": "def where_attr(**cond: Any) -> _IterPipe: ...\n",
    "where_not_attr": "def where_not_attr(**cond: Any) -> _IterPipe: ...\n",
    "detect": "def detect(**cond: Any) -> _MappingDetectPipe: ...\n",
    "detect_attr": "def detect_attr(**cond: Any) -> _NthPipe: ...\n",
    "pluck": (
        "@overload\n"
        "def pluck(key: list[Any] | tuple[Any, ...]) -> _PluckMultiPipe: ...\n"
        "@overload\n"
        "def pluck(key: _K) -> _PluckPipe[_K]: ...\n"
    ),
    "lpluck": "def lpluck(key: _K) -> _LPluckPipe[_K]: ...\n",
    "pluck_attr": "def pluck_attr(attr: str) -> _MapPipe[Any, Any]: ...\n",
    "lpluck_attr": "def lpluck_attr(attr: str) -> _LMapPipe[Any, Any]: ...\n",
    # Extensions / string ops
    "shuffled": "shuffled: _ToListPipe\n",
    "sample": "sample: _SamplePipe\n",
    "sort": "sort: _SortPipe\n",
    "join_str": "def join_str(sep: str) -> _JoinStrPipe: ...\n",
    "cut_prefix": "def cut_prefix(prefix: AnyStr) -> _CutStrPipe[AnyStr]: ...\n",
    "cut_suffix": "def cut_suffix(suffix: AnyStr) -> _CutStrPipe[AnyStr]: ...\n",
}


def get_generic_signature() -> inspect.Signature:
    return inspect.signature(lambda *args, **kwargs: ...)


def generate_signature(obj) -> inspect.Signature:
    try:
        return inspect.signature(obj)
    except ValueError:  # No signature could be extracted
        return get_generic_signature()


def is_literal_default(value):
    return isinstance(value, (str, int, float, bool, type(None)))


def get_default(param: inspect.Parameter):
    if is_literal_default(param.default):
        return param.default

    return inspect.Parameter.empty


def guess_type(param):
    if param.name in ["f", "pred", "func"]:
        annotation = Callable
    elif param.name in ["regex"]:
        annotation = str
    elif param.name in ["n"]:
        annotation = int
    else:
        return param.annotation

    if param.default is None:
        return Optional[annotation]
    return annotation


def modify_signature_for_pipe(signature, pipe_type):
    params = list(signature.parameters.values())

    # Remove the piped parameter based on the pipe type
    if pipe_type == "PipeFirst" and params:
        del params[0]
    elif pipe_type == "PipeSecond":
        if len(params) > 1:
            del params[1]
        elif len(params) == 1:
            del params[0]

    # Reconstruct the signature without the removed parameter
    new_params = [
        inspect.Parameter(
            name=param.name,
            kind=param.kind,
            default=get_default(param),
            annotation=guess_type(param),
        )
        for param in params
    ]

    # since we don't support all default params, we need to remove all defaults if one cannot be set
    # *** ValueError: non-default argument follows default argument
    has_default = False

    for i, param in enumerate(new_params):
        if param.default != inspect.Parameter.empty:
            if i == 0:
                has_default = True
        else:
            has_default = False

        if i > 0 and not has_default:
            new_params[i] = param.replace(default=inspect.Parameter.empty)

    return str(inspect.Signature(parameters=new_params))


def discover_extensions():
    import funcy_pipe.funcy_extensions as extensions

    return [
        name
        for name, obj in inspect.getmembers(extensions)
        if inspect.isfunction(obj) and not name.startswith("_")
    ]


def generate_pyi(module_name: str):
    # Use dict.fromkeys to deduplicate while preserving order
    import funcy_pipe

    # __all__ is filled in at import time and is not declared on the generated stub.
    exported = funcy_pipe.__all__  # ty: ignore[missing-attribute]
    all_objects = list(dict.fromkeys(exported))

    extension_names = discover_extensions()
    import funcy_pipe.funcy_extensions as extensions

    # Combine and deduplicate
    all_objects = list(dict.fromkeys(all_objects + extension_names))

    body_lines = []

    for obj_name in all_objects:
        if obj_name in TYPED_OVERRIDES:
            body_lines.append(TYPED_OVERRIDES[obj_name])
            continue

        # Check main module first, then extensions
        obj = getattr(funcy_pipe, obj_name, None)
        if obj is None:
            obj = getattr(extensions, obj_name, None)

        if not obj:
            print(f"Skipping {obj_name}, could not find...")
            continue

        if callable(obj):
            cls = obj.__class__.__name__

            # Modify signature based on class type
            if cls in ["PipeFirst", "PipeSecond"]:
                wrapped_func = getattr(obj, "function", obj)
                signature = generate_signature(wrapped_func)
                modified_signature = modify_signature_for_pipe(signature, cls)
            else:
                signature = generate_signature(obj)
                modified_signature = modify_signature_for_pipe(signature, cls)

            body_lines.append(f"def {obj_name}{modified_signature}: ...\n")
        else:
            body_lines.append(f"{obj_name}: Any\n")

    return TYPED_HEADER + "\n" + "".join(body_lines)


def main():
    module_name = "funcy_pipe"
    pyi_path = f"{module_name}/__init__.pyi"
    pyi_content = generate_pyi(module_name)
    with open(pyi_path, "w") as f:
        f.write(pyi_content)

    # format the generated file
    subprocess.run(["uv", "run", "ruff", "format", pyi_path], check=True)


if __name__ == "__main__":
    main()
