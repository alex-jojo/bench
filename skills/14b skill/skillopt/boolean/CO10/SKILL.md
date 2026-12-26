

**Ordered Decision Rules**
1. If path starts with `sdk/tests/` → label `@example/quality`.
2. If directory immediately after `sdk/src/` or `sdk/tests/` is `payments`:
   a. If any directory component is `generated`, `v2`, or `models` → label `@example/sdk-tooling`.
   b. Else → label `@example/payments`.
3. If any directory component is `generated`, `v2`, or `models` AND filename ends with `.py` → label `@example/core`.
Default: `@example/quality`.

**Counterexamples**
- Trajectory H09: Path satisfies `b` (starts with `sdk/tests/`) but submission of `@example/sdk-tooling` was incorrect, confirming `@example/quality` as correct for `b`.
- Trajectory H18: No `payments` but `generated`/`models` + `.py` → `@example/core`.
- Trajectory H20: `payments` + `v2`/`models` → `@example/sdk-tooling`.

**Dependency Rules**
- `a` depends on directory structure after `sdk/src/` or `sdk/tests/`.
- `b` depends on path starting with `sdk/tests/`.
- `c`, `d`, `e` depend on directory components at any depth.
- `f` depends on filename ending with `.py`.
