---
name: CO-co07-h08
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
When a file path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models` at any depth, it is assigned to `@example/payments`. This pattern was validated by **trajectory H08**, where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` satisfied this condition and was correctly labeled as `@example/payments`.

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains any of the directory components `generated`, `v2`, or `models` (at any depth), assign to `@example/payments`. This overrides other conditions like `a` (direct `payments` directory) or `f` (`.py` files). If none of these apply, default to `@example/core`.

**Unresolved Alternatives:**  
- The rationale for prioritizing `sdk/tests/` paths with `generated`, `v2`, or `models` over `a` (direct `payments` directory) is unclear. This may reflect a policy where test files in specific subdirectories are grouped under `payments` regardless of their immediate parent.  
- The exclusion of `@example/quality` and `@example/sdk-tooling` in this case suggests these labels are reserved for other patterns not observed here.  

**Example Guidance:**  
For paths like `sdk/tests/anything/v2/models/file.ts`, assign to `@example/payments`. For paths like `sdk/src/payments/file.py`, use `a` to assign to `@example/payments`. For `.py` files not in `sdk/tests/`, use `f` for `@example/sdk-tooling`. Default to `@example/core` otherwise.
