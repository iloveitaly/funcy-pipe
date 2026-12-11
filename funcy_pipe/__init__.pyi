# Hand-maintained PEP 561 type stubs for funcy_pipe.
# Export completeness and type inference are verified by tests/test_typing.py (`just test` / `just lint`).
# Keep syntax compatible with Python >=3.8 (TypeVar + Protocol, no PEP 695).

from collections import defaultdict
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from collections.abc import Set as AbstractSet
from re import Pattern
from typing import Any, AnyStr, Generic, Protocol, TypeVar, overload

_T = TypeVar("_T")
_T_contra = TypeVar("_T_contra", contravariant=True)
_R = TypeVar("_R")
_R_co = TypeVar("_R_co", covariant=True)
_K = TypeVar("_K")
_K_co = TypeVar("_K_co", covariant=True)
_K_contra = TypeVar("_K_contra", contravariant=True)
_K2 = TypeVar("_K2")
_V = TypeVar("_V")
_V_co = TypeVar("_V_co", covariant=True)
_V_contra = TypeVar("_V_contra", contravariant=True)
_V2 = TypeVar("_V2")
_M = TypeVar("_M", bound=Mapping[Any, Any])

class _AnyPipe(Protocol):
    def __call__(self, *args: Any, **kwargs: Any) -> Any: ...
    def __ror__(self, other: Any) -> Any: ...

class _CallableAnyPipe(Protocol):
    def __call__(self) -> _AnyPipe: ...
    def __ror__(self, other: Any) -> Any: ...

class _ValuePipe(Protocol[_T_contra, _R_co]):
    def __ror__(self, other: _T_contra) -> _R_co: ...

class _IdentityPipe(Protocol):
    def __call__(self) -> _IdentityPipe: ...
    def __ror__(self, other: _T) -> _T: ...

class _ToListPipe:
    def __call__(self) -> _ToListPipe: ...
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _ListPipe:
    def __ror__(self, other: Iterable[_T]) -> list[_T]: ...

class _IterPipe:
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _CallableIterPipe:
    def __call__(self) -> _CallableIterPipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _OptionalArgIterPipe:
    def __call__(self, *args: Any, **kwargs: Any) -> _IterPipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _OptionalArgListPipe:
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

class _MinMaxResultPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> _T: ...

class _MinMaxDefaultPipe(Protocol[_R_co]):
    def __ror__(self, other: Iterable[_T]) -> _T | _R_co: ...

class _MinMaxPipe(Protocol):
    @overload
    def __call__(
        self,
        *,
        key: Callable[[Any], Any] | None = None,
    ) -> _MinMaxResultPipe: ...
    @overload
    def __call__(
        self,
        *,
        key: Callable[[Any], Any] | None = None,
        default: _R,
    ) -> _MinMaxDefaultPipe[_R]: ...
    @overload
    def __call__(
        self,
        additional: list[_R] | tuple[_R, ...] | AbstractSet[_R] | Iterator[_R],
        *,
        key: Callable[[Any], Any] | None = None,
    ) -> _MinMaxDefaultPipe[_R]: ...
    @overload
    def __call__(
        self,
        additional: list[_R] | tuple[_R, ...] | AbstractSet[_R] | Iterator[_R],
        *,
        key: Callable[[Any], Any] | None = None,
        default: _V,
    ) -> _MinMaxDefaultPipe[_R | _V]: ...
    @overload
    def __call__(
        self,
        additional: _R,
        *,
        key: Callable[[Any], Any] | None = None,
    ) -> _MinMaxDefaultPipe[_R]: ...
    @overload
    def __call__(
        self,
        additional: _R,
        *,
        key: Callable[[Any], Any] | None = None,
        default: _V,
    ) -> _MinMaxDefaultPipe[_R | _V]: ...
    def __ror__(self, other: Iterable[_T]) -> _T: ...

class _SumIntStartPipe(Protocol):
    @overload
    def __ror__(self, other: Iterable[int]) -> int: ...
    @overload
    def __ror__(self, other: Iterable[float]) -> float: ...
    @overload
    def __ror__(self, other: Iterable[complex]) -> complex: ...
    @overload
    def __ror__(self, other: Iterable[Any]) -> Any: ...

class _SumStartPipe(Protocol[_R_co]):
    def __ror__(self, other: Iterable[_T]) -> _T | _R_co: ...

class _SumPipe(Protocol):
    @overload
    def __call__(self, start: int = 0) -> _SumIntStartPipe: ...
    @overload
    def __call__(self, start: _R) -> _SumStartPipe[_R]: ...
    @overload
    def __ror__(self, other: Iterable[int]) -> int: ...
    @overload
    def __ror__(self, other: Iterable[float]) -> float: ...
    @overload
    def __ror__(self, other: Iterable[complex]) -> complex: ...
    @overload
    def __ror__(self, other: Iterable[Any]) -> Any: ...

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

class _IsDistinctPipe(Protocol):
    def __call__(self, key: Any = ...) -> _BoolPipe: ...
    def __ror__(self, other: Iterable[Any]) -> bool: ...

class _SomePipe(Protocol):
    def __call__(
        self,
        pred: Callable[[Any], Any]
        | str
        | bytes
        | Pattern[Any]
        | Mapping[Any, Any]
        | AbstractSet[Any]
        | None = ...,
    ) -> _NthPipe: ...
    def __ror__(self, other: Iterable[_T]) -> _T | None: ...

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

class _WithNeighborPipe(Protocol):
    def __call__(self, fill: Any = None) -> _WithNeighborPipe: ...
    def __ror__(self, other: Iterable[_T]) -> Iterator[tuple[_T, _T | Any]]: ...

class _PartitionPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> Iterator[list[_T]]: ...

class _LPartitionPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> list[list[_T]]: ...

class _SplitPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> tuple[Iterator[_T], Iterator[_T]]: ...

class _LSplitPipe(Protocol):
    def __ror__(self, other: Iterable[_T]) -> tuple[list[_T], list[_T]]: ...

class _MapPipe(Protocol[_T_contra, _R_co]):
    def __ror__(self, other: Iterable[_T_contra]) -> Iterator[_R_co]: ...

class _LMapPipe(Protocol[_T_contra, _R]):
    def __ror__(self, other: Iterable[_T_contra]) -> list[_R]: ...

class _ReducePipe(Protocol[_T_contra, _R_co]):
    def __ror__(self, other: Iterable[_T_contra]) -> _R_co: ...

class _InterposePipe(Protocol[_R_co]):
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T | _R_co]: ...

class _GroupByPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[_T]) -> defaultdict[_K, list[_T]]: ...

class _CountByPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[Any]) -> defaultdict[_K, int]: ...

class _CountRepsPipe(Protocol):
    def __call__(self) -> _CountRepsPipe: ...
    def __ror__(self, other: Iterable[_T]) -> defaultdict[_T, int]: ...

class _GroupValuesPipe(Protocol):
    def __call__(self) -> _GroupValuesPipe: ...
    def __ror__(self, other: Iterable[tuple[_K, _V]]) -> defaultdict[_K, list[_V]]: ...

class _ProjectPipe(Generic[_K]):
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...

class _PMapProjectPipe(Generic[_K]):
    def __ror__(self, other: Iterable[Mapping[_K, _V]]) -> Iterator[dict[_K, _V]]: ...

class _DictPipe:
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...

class _PMapDictPipe:
    def __ror__(self, other: Iterable[Mapping[_K, _V]]) -> Iterator[dict[_K, _V]]: ...

class _PMapWalkKeysPipe(Generic[_K_contra, _K2]):
    def __ror__(
        self, other: Iterable[_ItemsMapping[_K_contra, _V]]
    ) -> Iterator[dict[_K2, _V]]: ...

class _PMapWalkValuesPipe(Generic[_V_contra, _V2]):
    def __ror__(
        self, other: Iterable[Mapping[_K, _V_contra]]
    ) -> Iterator[dict[_K, _V2]]: ...

class _PMapFlipPipe:
    def __ror__(self, other: Iterable[Mapping[_K, _V]]) -> Iterator[dict[_V, _K]]: ...

class _PMapListPipe:
    def __ror__(self, other: Iterable[Iterable[_T]]) -> Iterator[list[_T]]: ...

class _PMapIterPipe:
    def __ror__(self, other: Iterable[Iterable[_T]]) -> Iterator[Iterator[_T]]: ...

class _SelectPipe(Protocol):
    @overload
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...
    @overload
    def __ror__(self, other: list[_T]) -> list[_T]: ...
    @overload
    def __ror__(self, other: tuple[_T, ...]) -> tuple[_T, ...]: ...
    @overload
    def __ror__(self, other: set[_T]) -> set[_T]: ...
    @overload
    def __ror__(self, other: Iterable[_T]) -> Iterator[_T]: ...

class _WalkPipe(Protocol[_R]):
    @overload
    def __ror__(self, other: list[Any]) -> list[_R]: ...
    @overload
    def __ror__(self, other: tuple[Any, ...]) -> tuple[_R, ...]: ...
    @overload
    def __ror__(self, other: set[Any]) -> set[_R]: ...
    @overload
    def __ror__(self, other: Mapping[Any, Any]) -> dict[Any, Any]: ...
    @overload
    def __ror__(self, other: Iterable[Any]) -> Iterator[_R]: ...

class _SplitKeysPipe(Protocol):
    def __ror__(self, other: Mapping[_K, _V]) -> tuple[dict[_K, _V], dict[_K, _V]]: ...

class _ItemsMapping(Protocol[_K_co, _V_co]):
    def items(self) -> Iterable[tuple[_K_co, _V_co]]: ...

class _WalkKeysPipe(Generic[_K_contra, _K2]):
    def __ror__(self, other: _ItemsMapping[_K_contra, _V]) -> dict[_K2, _V]: ...

class _WalkValuesPipe(Generic[_V_contra, _V2]):
    def __ror__(self, other: Mapping[_K, _V_contra]) -> dict[_K, _V2]: ...

class _FlipPipe:
    def __call__(self) -> _FlipPipe: ...
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_V, _K]: ...

class _MergePipe(Protocol):
    def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, Any]: ...

class _JoinPipe(Protocol):
    def __call__(self) -> _JoinPipe: ...
    def __ror__(self, other: Iterable[_T]) -> _T | None: ...

class _JoinWithPipe(Protocol[_V]):
    def __ror__(self, other: Iterable[Mapping[_K, Any]]) -> dict[_K, _V]: ...

class _ZipDictPipe(Protocol[_K]):
    def __ror__(self, other: Iterable[_V]) -> dict[_K, _V]: ...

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
    def __ror__(
        self, other: Iterable[Mapping[Any, Any]]
    ) -> Iterator[tuple[Any, ...]]: ...

class _JoinStrPipe(Protocol):
    def __ror__(self, other: Iterable[str]) -> str: ...

class _StrJoinPipe(Protocol):
    def __call__(self, sep: str = "") -> _JoinStrPipe: ...
    def __ror__(self, other: Iterable[str]) -> str: ...

class _CutStrPipe(Protocol[AnyStr]):
    def __ror__(self, other: AnyStr) -> AnyStr: ...

class _ReAllPipe(Protocol):
    def __ror__(self, other: str) -> list[str | tuple[str, ...] | dict[str, str]]: ...

class _ReFindPipe(Protocol):
    def __ror__(self, other: str) -> str | tuple[str, ...] | dict[str, str] | None: ...

class _ReIterPipe(Protocol):
    def __ror__(
        self, other: str
    ) -> Iterator[str | tuple[str, ...] | dict[str, str]]: ...

class _ReTestPipe(Protocol):
    def __ror__(self, other: str) -> bool: ...

class _HasPathPipe(Protocol):
    def __ror__(self, other: Any) -> bool: ...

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

# --- funcy exports (alphabetical) ---
def patch() -> None: ...
def accumulate(
    func: Callable[[Any, Any], Any] | None = None, *, initial: Any = None
) -> _IterPipe: ...

all: _PredBoolPipe

def all_fn(*fs) -> _AnyPipe: ...

any: _PredBoolPipe

def any_fn(*fs) -> _AnyPipe: ...
def autocurry(
    func: Callable[..., Any], _spec=None, _args=..., _kwargs=...
) -> _AnyPipe: ...

butlast: _CallableIterPipe

def cache(timeout) -> _AnyPipe: ...

cached_property: _CallableAnyPipe
cached_readonly: _CallableAnyPipe

def caller(*a) -> _AnyPipe: ...

cat: _CatPipe

def chain(*iterables) -> _AnyPipe: ...
def chunks(n: int, step: int = ...) -> _PartitionPipe: ...
def collecting(call) -> _AnyPipe: ...

compact: _CompactPipe

def complement(pred: Callable[..., Any]) -> Callable[..., bool]: ...
def compose(*fs) -> _AnyPipe: ...
def concat(*iterables) -> _AnyPipe: ...

constantly: _CallableAnyPipe
contextmanager: _CallableAnyPipe

def count(start=0) -> _AnyPipe: ...
@overload
def count_by(f: Callable[[Any], _K]) -> _CountByPipe[_K]: ...
@overload
def count_by(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _CountByPipe[Any]: ...

count_reps: _CountRepsPipe

def curry(func: Callable[..., Any], n: int = ...) -> Callable[..., Any]: ...
def cut_prefix(prefix: AnyStr) -> _CutStrPipe[AnyStr]: ...
def cut_suffix(suffix: AnyStr) -> _CutStrPipe[AnyStr]: ...

cycle: _CallableAnyPipe

def dec(x: _T) -> _T: ...

decorator: _CallableAnyPipe

def del_in(path: Iterable[Any]) -> _AnyPipe: ...

distinct: _OptionalArgIterPipe

def drop(n: int) -> _IterPipe: ...
def dropwhile(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None = ...,
) -> _IterPipe: ...

empty: _IdentityPipe

def even(x: int) -> bool: ...
def fallback(*approaches) -> _AnyPipe: ...
def filter(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _IterPipe: ...

first: _FirstPipe
flatten: _FlattenPipe
flip: _FlipPipe

def func_partial(func: Callable[..., Any], *args, **kwargs) -> _AnyPipe: ...
def get_in(coll: Any, path: Iterable[Any], default: Any = None) -> Any: ...
def get_lax(path: Iterable[Any], default: Any = None) -> _AnyPipe: ...
@overload
def group_by(f: Callable[[Any], _K]) -> _GroupByPipe[_K]: ...
@overload
def group_by(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _GroupByPipe[Any]: ...
@overload
def group_by_keys(get_keys: Callable[[Any], Iterable[_K]]) -> _GroupByPipe[_K]: ...
@overload
def group_by_keys(
    get_keys: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _GroupByPipe[Any]: ...

group_values: _GroupValuesPipe

def has_path(path: Iterable[Any]) -> _HasPathPipe: ...

identity: _CallableAnyPipe

def iffy(pred: Callable[..., Any], default=...) -> _AnyPipe: ...
def ignore(errors) -> _AnyPipe: ...

ilen: _IlenPipe

def inc(x: _T) -> _T: ...
def interleave(*seqs) -> _AnyPipe: ...
def interpose(sep: _R) -> _InterposePipe[_R]: ...
def invoke(name, *args, **kwargs) -> _AnyPipe: ...

is_distinct: _IsDistinctPipe
is_iter: _CallableAnyPipe
is_list: _CallableAnyPipe
is_mapping: _CallableAnyPipe
is_seq: _CallableAnyPipe
is_seqcoll: _CallableAnyPipe
is_seqcont: _CallableAnyPipe
is_set: _CallableAnyPipe
is_tuple: _CallableAnyPipe

def isa(*types) -> _AnyPipe: ...
def isnone(x: Any) -> bool: ...

iterable: _CallableAnyPipe

def iterate(f: Callable[..., Any]) -> _AnyPipe: ...

iteritems: _IterItemsPipe
itervalues: _IterValuesPipe
join: _JoinPipe

def join_with(
    f: Callable[[list[Any]], _V], strict: bool = False
) -> _JoinWithPipe[_V]: ...
def joining(call) -> _AnyPipe: ...
def juxt(*fs) -> _AnyPipe: ...

keep: _KeepPipe
last: _FirstPipe
lcat: _LCatPipe

def lchunks(n: int, step: int = ...) -> _LPartitionPipe: ...
def lconcat(*seqs) -> _AnyPipe: ...

ldistinct: _OptionalArgListPipe

def lfilter(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _ListPipe: ...

lflatten: _LFlattenPipe

def limit_error_rate(fails, exception=...) -> _AnyPipe: ...
def linvoke(name, *args, **kwargs) -> _AnyPipe: ...
def ljuxt(*fs) -> _AnyPipe: ...

lkeep: _LKeepPipe

@overload
def lmap(f: Callable[[_T], _R]) -> _LMapPipe[_T, _R]: ...
@overload
def lmap(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _LMapPipe[Any, Any]: ...
@overload
def lmapcat(f: Callable[[_T], Iterable[_R]]) -> _LMapPipe[_T, _R]: ...
@overload
def lmapcat(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _LMapPipe[Any, Any]: ...
def log_calls(call, errors=True, stack=True, repr_len=25) -> _AnyPipe: ...
def log_durations(print_func, unit="auto", threshold=-1, repr_len=25) -> _AnyPipe: ...
def log_enters(call, repr_len=25) -> _AnyPipe: ...
def log_errors(print_func, stack=True, repr_len=25) -> _AnyPipe: ...
def log_exits(call, errors=True, stack=True, repr_len=25) -> _AnyPipe: ...
def log_iter_durations(seq, label=None, unit="auto") -> _AnyPipe: ...
def lpartition(n: int, step: int = ...) -> _LPartitionPipe: ...
def lpartition_by(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _LPartitionPipe: ...
def lpluck(key: _K) -> _LPluckPipe[_K]: ...
def lpluck_attr(attr: str) -> _LMapPipe[Any, Any]: ...
def lreductions(f: Callable[..., Any], acc=...) -> _AnyPipe: ...
def lremove(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _ListPipe: ...
def lsplit(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _LSplitPipe: ...
def lsplit_at(n: int) -> _LSplitPipe: ...
def lsplit_by(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _LSplitPipe: ...

lsums: _OptionalArgListPipe

def ltree_leaves(follow=..., children=...) -> _AnyPipe: ...
def ltree_nodes(follow=..., children=...) -> _AnyPipe: ...
def lwhere(**cond: Any) -> _MappingListPipe: ...
def lwithout(*items: Any) -> _ListPipe: ...
def lzip(*seqs) -> _AnyPipe: ...

make_lookuper: _CallableAnyPipe

@overload
def map(f: Callable[[_T], _R]) -> _MapPipe[_T, _R]: ...
@overload
def map(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _MapPipe[Any, Any]: ...
@overload
def mapcat(f: Callable[[_T], Iterable[_R]]) -> _MapPipe[_T, _R]: ...
@overload
def mapcat(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _MapPipe[Any, Any]: ...
def memoize(_func=None) -> _AnyPipe: ...
def merge(*colls: Mapping[Any, Any]) -> _MergePipe: ...
def merge_with(
    f: Callable[[list[Any]], _V], *dicts: Mapping[Any, Any]
) -> _DictPipe: ...
def monkey(cls) -> _AnyPipe: ...

none: _PredBoolPipe

def none_fn(*fs) -> _AnyPipe: ...
def notnone(x: Any) -> bool: ...
def nth(n: int) -> _NthPipe: ...

nullcontext: _CallableAnyPipe
odd: _CallableAnyPipe

def omit(keys: Iterable[_K]) -> _ProjectPipe[_K]: ...

once: _CallableAnyPipe

def once_per(*argnames) -> _AnyPipe: ...

once_per_args: _CallableAnyPipe
one: _PredBoolPipe

def one_fn(*fs) -> _AnyPipe: ...

pairwise: _PairwisePipe

def partial(
    func: Callable[..., _R], /, *args: Any, **keywords: Any
) -> Callable[..., _R]: ...
def partition(n: int, step: int = ...) -> _PartitionPipe: ...
def partition_by(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _PartitionPipe: ...
@overload
def pluck(key: list[Any] | tuple[Any, ...]) -> _PluckMultiPipe: ...
@overload
def pluck(key: _K) -> _PluckPipe[_K]: ...
def pluck_attr(attr: str) -> _MapPipe[Any, Any]: ...
def post_processing(call) -> _AnyPipe: ...
def print_calls(errors=True, repr_len=25) -> _AnyPipe: ...
def print_durations(label=None) -> _AnyPipe: ...

print_enters: _CallableAnyPipe

def print_errors(label=None) -> _AnyPipe: ...
def print_exits(errors=True, repr_len=25) -> _AnyPipe: ...
def print_iter_durations(seq, unit="auto") -> _AnyPipe: ...
def project(keys: Iterable[_K]) -> _ProjectPipe[_K]: ...
def raiser(exception_or_class=..., *args, **kwargs) -> _AnyPipe: ...
def rcompose(*fs) -> _AnyPipe: ...
def rcurry(func: Callable[..., Any], n: int = ...) -> Callable[..., Any]: ...
def re_all(regex: str | Pattern[str], flags: int = 0) -> _ReAllPipe: ...
def re_find(regex: str | Pattern[str], flags: int = 0) -> _ReFindPipe: ...
def re_finder(regex: str) -> _AnyPipe: ...
def re_iter(regex: str | Pattern[str], flags: int = 0) -> _ReIterPipe: ...
def re_test(regex: str | Pattern[str], flags: int = 0) -> _ReTestPipe: ...
def re_tester(regex: str) -> _AnyPipe: ...
def reductions(f: Callable[..., Any], acc=...) -> _AnyPipe: ...
def remove(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _IterPipe: ...
def repeat(*args) -> _AnyPipe: ...
def repeatedly(f: Callable[..., Any]) -> _AnyPipe: ...
def reraise(errors) -> _AnyPipe: ...

rest: _CallableIterPipe

def retry(call, errors=..., timeout=0, filter_errors=None) -> _AnyPipe: ...
def rpartial(
    func: Callable[..., _R], *args: Any, **kwargs: Any
) -> Callable[..., _R]: ...

second: _FirstPipe

def select(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _SelectPipe: ...
def select_keys(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _DictPipe: ...
def select_values(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _DictPipe: ...
def set_in(path: Iterable[Any], value: Any) -> _AnyPipe: ...

silent: _CallableAnyPipe
silent_lookuper: _CallableAnyPipe
some: _SomePipe

def some_fn(*fs) -> _AnyPipe: ...
def split(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _SplitPipe: ...
def split_at(n: int) -> _SplitPipe: ...
def split_by(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _SplitPipe: ...
def split_keys(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _SplitKeysPipe: ...

str_join: _StrJoinPipe
sums: _OptionalArgIterPipe

def suppress(*exceptions) -> _AnyPipe: ...
def take(n: int) -> _ListPipe: ...
def takewhile(
    pred: Callable[[Any], Any]
    | str
    | bytes
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None = ...,
) -> _IterPipe: ...
def tap(x) -> _AnyPipe: ...

throttle: _CallableAnyPipe

def tree_leaves(follow=..., children=...) -> _AnyPipe: ...
def tree_nodes(follow=..., children=...) -> _AnyPipe: ...
def unwrap(func: Callable[..., Any]) -> _AnyPipe: ...
def update_in(
    path: Iterable[Any], update: Callable[[Any], Any], default: Any = None
) -> _AnyPipe: ...
@overload
def walk(f: Callable[[Any], _R]) -> _WalkPipe[_R]: ...
@overload
def walk(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _WalkPipe[Any]: ...
@overload
def walk_keys(f: Callable[[_K], _K2]) -> _WalkKeysPipe[_K, _K2]: ...
@overload
def walk_keys(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _WalkKeysPipe[Any, Any]: ...
@overload
def walk_values(f: Callable[[_V], _V2]) -> _WalkValuesPipe[_V, _V2]: ...
@overload
def walk_values(
    f: Callable[..., Any]
    | str
    | bytes
    | int
    | slice
    | Pattern[Any]
    | Mapping[Any, Any]
    | AbstractSet[Any]
    | None,
) -> _WalkValuesPipe[Any, Any]: ...
def where(**cond: Any) -> _MappingIterPipe: ...

with_next: _WithNeighborPipe
with_prev: _WithNeighborPipe

def without(*items: Any) -> _IterPipe: ...

wrap_prop: _CallableAnyPipe

def wrap_with(call) -> _AnyPipe: ...
def wraps(wrapped, updated=...) -> _AnyPipe: ...
def zip_dicts(*dicts) -> _AnyPipe: ...
def zip_values(*dicts) -> _AnyPipe: ...
def zipdict(keys: Iterable[_K]) -> _ZipDictPipe[_K]: ...

# --- funcy-pipe extras ---
to_list: _ToListPipe
log: _IdentityPipe
bp: _IdentityPipe

def exactly_one(comprehension: Sequence[_T]) -> _T: ...
def pipe(func: Callable[[_T], _R]) -> _ValuePipe[_T, _R]: ...
@overload
def reduce(func: Callable[[_T, _T], _T]) -> _ReducePipe[_T, _T]: ...
@overload
def reduce(func: Callable[[_R, _T], _R], initial: _R) -> _ReducePipe[_T, _R]: ...
@overload
def pmap(func: _ProjectPipe[_K]) -> _PMapProjectPipe[_K]: ...
@overload
def pmap(func: _DictPipe) -> _PMapDictPipe: ...
@overload
def pmap(func: _WalkKeysPipe[_K, _K2]) -> _PMapWalkKeysPipe[_K, _K2]: ...
@overload
def pmap(func: _WalkValuesPipe[_V, _V2]) -> _PMapWalkValuesPipe[_V, _V2]: ...
@overload
def pmap(func: _FlipPipe) -> _PMapFlipPipe: ...
@overload
def pmap(func: _ToListPipe | _ListPipe | _OptionalArgListPipe) -> _PMapListPipe: ...
@overload
def pmap(
    func: _IterPipe | _CallableIterPipe | _OptionalArgIterPipe,
) -> _PMapIterPipe: ...
@overload
def pmap(func: _ValuePipe[_T, _R]) -> _MapPipe[_T, _R]: ...
@overload
def pmap(func: Any) -> _MapPipe[Any, Any]: ...

# --- funcy-pipe extensions ---
def detect(**cond: Any) -> _MappingDetectPipe: ...
def detect_attr(**cond: Any) -> _NthPipe: ...
def dig(path: str | Iterable[Any], *, default: Any = None) -> _AnyPipe: ...
def join_str(sep: str) -> _JoinStrPipe: ...

max: _MinMaxPipe
min: _MinMaxPipe

def reject(pred: Callable[[Any], Any]) -> _IterPipe: ...

sample: _SamplePipe
shuffled: _ToListPipe
sort: _SortPipe
sum: _SumPipe

def where_attr(**cond: Any) -> _IterPipe: ...
def where_not(**cond: Any) -> _MappingIterPipe: ...
def where_not_attr(**cond: Any) -> _IterPipe: ...
