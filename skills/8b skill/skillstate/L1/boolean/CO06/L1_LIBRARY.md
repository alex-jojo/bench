# L1 Skill Library

## CO06-001

The reusable skill is:\
If the path starts with `sdk/tests/` and contains a directory named `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. If the filename ends with `.py`, the team is `@example/core`. Otherwise, the team is `@example/quality`.\

**Testable Condition**:\
If the path satisfies `b` (starts with `sdk/tests/`) **and** contains `c`, `d`, or `e` (directories `generated`, `v2`, or `models`), the team is `@example/sdk-tooling`. Otherwise, if `a` (directory after `sdk/src/`/`sdk/tests/` is `payments`) is true, the team is `@example/payments`. If `f` (filename ends with `.py`) is true, the team is `@example/core`. Otherwise, default to `@example/quality`.\

**Rejection**:\
The submitted label `@example/core` is invalid for paths that meet `b` (e.g., `sdk/tests/orders/...`) or `a` (e.g., `sdk/tests/payments/...`), as these conditions override `f`.

## CO06-002

The reusable skill is to prioritize the presence of a `generated` directory in the file path, which maps to the `@example/sdk-tooling` team. If no `generated` directory is found, the team is determined by whether the path starts with `sdk/tests/` (mapped to `@example/quality`), or whether it starts with `sdk/src/payments/` or `sdk/tests/payments/` (mapped to `@example/core`). If none of these conditions apply, the default team is `@example/payments`.

**Testable Condition**:\
If the path contains a directory component named `generated`, the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/core`. Otherwise, the team defaults to `@example/payments`.\

This rule resolves the example case by assigning the second path to `@example/quality` (since it starts with `sdk/tests/` but lacks `generated`), rejecting the submitted `@example/payments` label. The first path is correctly mapped to `@example/sdk-tooling` due to the `generated` directory.

## CO06-003

The skill is to determine the owning team based on the path's structure. If the path satisfies condition **a** (payments directory in `sdk/src/` or `sdk/tests/`), assign `@example/payments`. If the path includes both **c** (generated) and **e** (models) directories at any depth, assign `@example/sdk-tooling`. Otherwise, default to `@example/quality`. This rule avoids incorrect quality assignments by prioritizing specific structural patterns tied to payments and SDK tooling.

**Testable condition**:\
If `a` is true → `@example/payments`.\
Else if `c` and `e` are both true → `@example/sdk-tooling`.\
Else → `@example/quality`.\

This skill correctly excludes quality for paths in payments directories or generated/models structures, aligning with the observed feedback.

## CO06-004

The correct team is determined by the presence of specific directory structures in the file path. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, it belongs to `@example/payments`. If it starts with `sdk/tests/`, it belongs to `@example/quality`. If any directory component is `generated`, `v2`, or `models`, it belongs to `@example/sdk-tooling`. Otherwise, it defaults to `@example/core`. The submitted label `@example/sdk-tooling` was incorrect for paths like `sdk/src/orders/v1/custom/models/dispatch.py` because the presence of `models` (condition e) was misinterpreted. The skill should prioritize conditions in order: a > b > (c/d/e) > default.

**Testable Condition**:\
If the path satisfies condition a (`payments` directory after `sdk/src` or `sdk/tests`), the team is `@example/payments`. If condition b (`sdk/tests/`) is met, the team is `@example/quality`. If any directory is `generated`, `v2`, or `models` (condition c/d/e), the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core`.\

**Rejection**:\
The label `@example/sdk-tooling` is rejected for paths where conditions a or b are met, as they take precedence.

## CO06-005

The reusable skill is to determine the team based on the path's structure: if the path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`, it belongs to `@example/quality`. If it starts with `sdk/tests/` but none of those directories are present, it defaults to `@example/core`. Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, it belongs to `@example/payments`. Files ending with `.py` are assigned to `@example/sdk-tooling` if they meet other criteria. This rule ensures consistent team assignment by prioritizing specific directory patterns over file extensions.

## CO06-006

The reusable skill is to determine the team based on the file path's structure. If the path starts with `sdk/src/` or `sdk/tests/`, the team is `@example/payments`. This rule aligns with the observed examples where paths in these directories are consistently assigned to the payments team, regardless of deeper directory components like `v2` or `payments`. The presence of `v2` or other directories does not override this primary condition.

**Testable Condition**:\
If the path starts with `sdk/src/` or `sdk/tests/`, then the team is `@example/payments`.\
**Rejection**: This rule excludes `@example/quality`, `@example/sdk-tooling`, and `@example/core` for paths in `sdk/src/` or `sdk/tests/`.

## CO06-007

The reusable skill is to determine the team based on the path's structure by evaluating conditions in order:\
1. **If the path's directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`**, assign to `@example/payments`.\
2. **If the path starts with `sdk/tests/`**, assign to `@example/sdk-tooling`.\
3. **If any directory component is `generated`, `v2`, or `models` (at any depth)**, assign to `@example/quality`.\
4. **If none of the above, and the filename ends with `.py`**, assign to `@example/core`.\

This prioritizes `payments`-related files first, then test files, followed by utility or model-related directories, and defaults to Python files if no other condition applies. The example path satisfies condition 3 (containing `v2` and `models`) and is correctly mapped to `@example/quality`.
