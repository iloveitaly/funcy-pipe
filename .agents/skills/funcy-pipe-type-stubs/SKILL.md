---
name: funcy-pipe-type-stubs
description: >-
  Maintain and update funcy-pipe's hand-written PEP 561 type stubs in
  funcy_pipe/__init__.pyi and type tests in tests/test_typing.py. Use whenever
  upgrading funcy (including funcy 2.2+ upstream stubs), adding or changing
  exports in funcy_pipe/__init__.py or funcy_pipe/funcy_extensions.py, fixing
  test_stub_covers_all_exports failures, adding PIPE_FIRST_EXCEPTIONS entries,
  or improving pipe type inference under ty.
---

# Maintaining `funcy_pipe/__init__.pyi`

`funcy-pipe` maintains its PEP 561 type stubs **by hand** in `funcy_pipe/__init__.pyi` (shipped with `funcy_pipe/py.typed`). There is no stub generator script.

Completeness and correctness are enforced automatically by:
- `tests/test_typing.py::test_stub_covers_all_exports` — parses `funcy_pipe/__init__.pyi` via `ast` and verifies its public names match `set(funcy_pipe.__all__) | extensions` with zero missing or extra entries.
- `tests/test_typing.py` — `assert_type` and negative `# ty: ignore[unsupported-operator]` tests checked statically by `ty` (with `unused-ignore-comment = "error"`) and executed at runtime by `pytest`.

## Architecture & File Layout

`funcy_pipe/__init__.pyi` has four sections:
1. **TypeVars & private `_...Pipe` `Protocol`s** (prefixed with `_` so they are not treated as public exports).
2. **`# --- funcy exports (alphabetical) ---`** — `patch`, unwrapped `PIPE_FIRST_OMISSIONS`, and piped `funcy` functions.
3. **`# --- funcy-pipe extras ---`** — `to_list`, `log`, `bp`, `exactly_one`, `pipe`, `reduce`, `pmap`.
4. **`# --- funcy-pipe extensions ---`** — functions from `funcy_pipe/funcy_extensions.py`.

Do **not** add `def __getattr__(name: str) -> Any: ...` to `__init__.pyi`; explicit exports keep autocomplete complete and ensure typos like `fp.mapp(...)` fail type-checking.

## Critical Typing Rules

Follow these rules whenever editing `funcy_pipe/__init__.pyi`:

1. **Put LHS type variables on `__ror__`, never on the factory function.**
   Python solves factory type parameters at call time (`fp.to_list()`, `fp.project(["a"])`) *before* `|` sees the LHS. Putting LHS-dependent type variables on the factory collapses them to `Unknown`.
   ```python
   # Good: _V is bound when `other | pipe` is evaluated
   class _ProjectPipe(Protocol[_K]):
       def __ror__(self, other: Mapping[_K, _V]) -> dict[_K, _V]: ...


   def project(keys: Iterable[_K]) -> _ProjectPipe[_K]: ...
   ```

2. **Use callable `Protocol` instances for zero-arg and optional-arg pipes.**
   Users pipe both bare (`xs | fp.to_list`, `xs | fp.compact`, `xs | fp.first`) and called (`xs | fp.to_list()`, `xs | fp.compact()`). Typing them as `def to_list() -> _ToListPipe` breaks the bare form. Declare a protocol with both `__call__` and `__ror__`, and annotate the export as an instance (`to_list: _ToListPipe`).

3. **Keep Python 3.8+ syntax in `.pyi` and type tests.**
   `pyproject.toml` declares `requires-python = ">=3.8"` and `ty` checks against Python 3.8:
   - Use `TypeVar` + `Protocol[...]` (no PEP 695 `def __ror__[T]` or `class Foo[K]`).
   - Do not import `TypeGuard` or `TypeAlias` from `typing` or `typing_extensions` in `__init__.pyi` (`typing_extensions` is not a runtime dependency).
   - In `tests/test_typing.py`, keep `assert_type` inside `if TYPE_CHECKING: from typing_extensions import assert_type` with a runtime pass-through fallback so `pytest` passes on Python 3.8–3.14 and `ty` enforces real assertions.

4. **Respect container invariance and protocol variance.**
   - `list` and `set` are invariant. For `compact`, keep non-optional overloads (`list[_T] -> list[_T]`, `set[_T] -> set[_T]`) alongside `list[_T | None] -> list[_T]` so `list[int] | fp.compact()` doesn't fall through to `Iterator[int]`.
   - For protocols whose `__ror__` returns `list[_R]` or `dict[_K, _V]` (invariant), use invariant `_R` / `_K` / `_V` on `Protocol[...]` — `ty` errors on invalid variance (`invalid-protocol`).
   - For functions like `walk(len)` where `len` takes `Sized` and the LHS is `list[str]`, avoid putting the element type on `Protocol[...]` so `list[str]` isn't rejected against invariant `list[Sized]`.
   - `Mapping[KT, VT_co]` is invariant in `KT`. For key-transforming pipes like `walk_keys(len)`, type `__ror__`'s input with a read-only covariant `_ItemsMapping[_K_contra, _V]` (`def items(self) -> Iterable[tuple[_K_co, _V_co]]: ...`) so `dict[str, str] | fp.walk_keys(len)` works while `{1: "a"} | fp.walk_keys(str.lower)` still errors.
   - Keep pipe return types used in `pmap` overloads as **nominal** classes (`class _DictPipe:` / `class _WalkValuesPipe(Generic[...]):`), not structural `Protocol`s, so unrelated pipes (e.g. `_WalkValuesPipe` vs `_ProjectPipe`) cannot structurally cross-match the wrong `pmap` overload. Only types satisfied by user-supplied objects (`_ItemsMapping`, `_ValuePipe`) should be `Protocol`s.

5. **Accept `funcy`'s extended predicate and function semantics.**
   Many `funcy` helpers (`filter`, `select_keys`, `split_keys`, `all`, `map`, `group_by`, etc.) accept regex strings, `Pattern`, `Mapping`, `AbstractSet`, `int`, `slice`, or `None` in addition to callables. Provide a typed `Callable` overload first for inference, plus an extended-func/pred overload so valid `funcy` calls like `d | fp.split_keys(r"^_")` and `xs | fp.all({"ok", "skip"})` do not produce false errors.

6. **Keep runtime wrapping (`PipeFirst` vs `PipeSecond` vs `PIPE_FIRST_OMISSIONS`) aligned with stubs.**
   - Functions whose first parameter is the piped collection/target belong in `PIPE_FIRST_EXCEPTIONS` in `funcy_pipe/__init__.py`.
   - Functions intentionally left unwrapped belong in `PIPE_FIRST_OMISSIONS` (e.g. `get_in`, `partial`, `rpartial`, `curry`, `rcurry`, `complement`, `inc`, `dec`, `even`, `isnone`, `notnone`) and should be typed as plain functions in `__init__.pyi`.
   - In `funcy_pipe/funcy_extensions.py`, prefix internal helpers with `_` (public module-level functions are treated as exports) and register extensions via `_register(fn, wrapper)` (`setattr`) so `ty` does not emit `invalid-assignment` against `__init__.pyi`.

7. **Fallback typing for less-common `funcy` exports.**
   When adding a new piped `funcy` function that doesn't need custom generics yet, use `name: _CallableAnyPipe` (0-arg) or `def name(...) -> _AnyPipe: ...` (with args), using `= ...` for non-literal defaults like `EMPTY`. Never drop `*args` (`VAR_POSITIONAL`) parameters.

## Workflows

### Adding or editing a `funcy-pipe` export or extension

1. Implement the function in `funcy_pipe/__init__.py` or `funcy_pipe/funcy_extensions.py`.
2. Add or update its declaration (and any new `_...Pipe` protocol) in `funcy_pipe/__init__.pyi`.
3. Add positive `assert_type(...)` coverage (and negative `# ty: ignore[unsupported-operator]` cases if it constrains the LHS type) in `tests/test_typing.py`.
4. Run the verification checklist below.

### Upgrading `funcy` (including `funcy` 2.2+)

1. Bump `funcy` in `pyproject.toml` and run `uv sync`.
2. Run `just test` — `test_stub_covers_all_exports` will report any newly added or removed `funcy` exports.
3. Audit every new `funcy` function's signature (`inspect.signature(getattr(funcy, name))`):
   - If its first parameter is the piped collection/target, add it to `PIPE_FIRST_EXCEPTIONS` in `funcy_pipe/__init__.py` and add a runtime test in `tests/test_pipe_basic.py`.
   - Check if any `funcy_pipe/funcy_extensions.py` function was merged upstream (e.g., `shuffled()` is queued for `funcy` 2.2 — remove the duplicate extension once `funcy>=2.2` is required, and verify `PipeFirst`/stub behavior).
4. Add declarations for new exports in `funcy_pipe/__init__.pyi` and `assert_type` tests in `tests/test_typing.py`.
5. **Once `funcy` 2.2 ships upstream `.pyi` stubs (`py.typed`):**
   - Replace the manual stubs for unwrapped `PIPE_FIRST_OMISSIONS` functions (`partial`, `rpartial`, `curry`, `rcurry`, `isnone`, `notnone`, `inc`, `dec`, `even`, `complement`, `get_in`) with PEP 484 redundant re-exports:
     ```python
     from funcy import (
         complement as complement,
         curry as curry,
         dec as dec,
         even as even,
         get_in as get_in,
         inc as inc,
         isnone as isnone,
         notnone as notnone,
         partial as partial,
         rcurry as rcurry,
         rpartial as rpartial,
     )
     ```
     `test_stub_covers_all_exports` already recognizes `alias.asname == alias.name` as a public re-export.
   - Reference `funcy`'s installed `.pyi` files (`colls.pyi`, `seqs.pyi`, `strings.pyi`, etc.) when refining overloads on piped functions in `funcy_pipe/__init__.pyi`.

## Verification Checklist

Run all of these before finishing:

```bash
just test
just lint
CI=1 just lint
```

Confirm `tests/test_typing.py` is actually being checked by `ty` if you touched `[tool.ty.src]` in `pyproject.toml`:

```bash
uv run ty check -vv . 2>&1 | grep test_typing
```
