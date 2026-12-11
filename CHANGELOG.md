# [0.14.0](https://github.com/iloveitaly/funcy-pipe/compare/v0.13.0...v0.14.0) (2025-11-04)


### Features

* add dig function for nested dict lookup with defaults ([bb77168](https://github.com/iloveitaly/funcy-pipe/commit/bb77168c36da13ea33d272138595c693d5c22835))



# [0.13.0](https://github.com/iloveitaly/funcy-pipe/compare/v0.12.0...v0.13.0) (2025-09-23)


### Features

* add detect and detect_attr functions for Ruby-style element finding ([#78](https://github.com/iloveitaly/funcy-pipe/issues/78)) ([34ce2b3](https://github.com/iloveitaly/funcy-pipe/commit/34ce2b3254d6f516443f76e2a0974f19dcd23966))



# [0.12.0](https://github.com/iloveitaly/funcy-pipe/compare/v0.11.2...v0.12.0) (2025-09-10)


### Features

* `sample` function to support generators and filter objects ([#76](https://github.com/iloveitaly/funcy-pipe/issues/76)) ([3ffaae1](https://github.com/iloveitaly/funcy-pipe/commit/3ffaae164a008f981565c0b5bc71f2976579a1c6))



## [0.16.0](https://github.com/iloveitaly/funcy-pipe/compare/v0.15.0...v0.16.0) (2026-12-11)


### Features

* **stubs:** add pmap overloads for pipe helpers ([ba44adc](https://github.com/iloveitaly/funcy-pipe/commit/ba44adc23e338d3e6c6f69eb57386f7431542e42))
* **typing:** replace stub generator with hand-maintained stubs ([231801e](https://github.com/iloveitaly/funcy-pipe/commit/231801ea1276c1c2dd16bcacee600ac018886925))


### Bug Fixes

* **typing:** allow covariant key types in walk_keys ([924f879](https://github.com/iloveitaly/funcy-pipe/commit/924f879578610daad3233904c846d5c8beaf7788))
* **typing:** use covariant _ItemsMapping for walk_keys and expand type tests ([924f879](https://github.com/iloveitaly/funcy-pipe/commit/924f879578610daad3233904c846d5c8beaf7788))
* **typing:** use nominal pipe classes and explicit pmap overloads ([ba44adc](https://github.com/iloveitaly/funcy-pipe/commit/ba44adc23e338d3e6c6f69eb57386f7431542e42))

## [0.15.0](https://github.com/iloveitaly/funcy-pipe/compare/v0.14.0...v0.15.0) (2026-12-05)


### Features

* add py.typed, typed pipe protocols, and fix PIPE_FIRST_EXCEPTIONS ([72e8706](https://github.com/iloveitaly/funcy-pipe/commit/72e870671e104e442093a4295fcca25e4c6d8f1f))
* require funcy&gt;=2.1, fix reduce export, and switch typechecker to ty ([1c5083d](https://github.com/iloveitaly/funcy-pipe/commit/1c5083dda8bada10ec10f44f5cee40024bbd34fc))
* **typing:** add typed pipe stubs and py.typed marker ([72e8706](https://github.com/iloveitaly/funcy-pipe/commit/72e870671e104e442093a4295fcca25e4c6d8f1f))


### Bug Fixes

* dedupe __all__ in generate_stub and linter-safe getattr ([4a0faf3](https://github.com/iloveitaly/funcy-pipe/commit/4a0faf39f07800c13f2265119e1dee8a9bd24b55))
* support optional initial argument in reduce ([1c5083d](https://github.com/iloveitaly/funcy-pipe/commit/1c5083dda8bada10ec10f44f5cee40024bbd34fc))


### Documentation

* update install instructions to use uv over poetry ([41e84cd](https://github.com/iloveitaly/funcy-pipe/commit/41e84cd22f8c98d5468a96fc3fe136e1ea27644a))

## [0.11.2](https://github.com/iloveitaly/funcy-pipe/compare/v0.11.1...v0.11.2) (2025-09-10)


### Bug Fixes

* lazy evaluation bug in funcy_extensions.patch() function ([#72](https://github.com/iloveitaly/funcy-pipe/issues/72)) ([ddb14dd](https://github.com/iloveitaly/funcy-pipe/commit/ddb14dd3cc9df957d09aa68a101c073792983b15))



## [0.11.1](https://github.com/iloveitaly/funcy-pipe/compare/v0.11.0...v0.11.1) (2024-08-20)


### Bug Fixes

* more pipe omissions ([61a7db6](https://github.com/iloveitaly/funcy-pipe/commit/61a7db6656a80671cb4fb8956c6854fc418458c3))
