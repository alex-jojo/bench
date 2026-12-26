

Ordered Decision Rules:
1. If a is true → label @example/payments
   a = directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. If b is true → label @example/quality
   b = path starts with `sdk/tests/`
3. If any of c, d, or e is true → label @example/sdk-tooling
   c = directory component is `generated`
   d = directory component is `v2`
   e = directory component is `models`
Default: @example/core

**Dependency Rules**
- To evaluate condition3 (c/d/e), split the path into components and check for `generated`, `v2`, or `models` at any depth.
- For condition1 (a), check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
- For condition2 (b), verify the path starts with `sdk/tests/`.

**State Transition Rules**
- Action: Label selection based on first-matched condition.
- Prior values: Path components and facts (a-f).
- New values: Label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`).
- Unchanged: Original path and facts not used in the matched condition.

**Selection Constraints**
- Only one label is selected per trajectory based on the first-matched condition.
- `@example/core` is used only when all conditions (a, b, c/d/e) are false.
