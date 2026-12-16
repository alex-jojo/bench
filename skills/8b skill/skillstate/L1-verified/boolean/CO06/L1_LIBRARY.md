# L1 Skill Library

## CO06-001

The revised skill prioritizes the `a` condition (payments directory) first, ensuring it overrides other conditions. If `a` is true, the team is `@example/payments`. If not, it checks if the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (conditions `b` and `c`/`d`/`e`), assigning `@example/sdk-tooling`. If neither applies, it checks if the filename ends with `.py` (condition `f`), assigning `@example/core`. Otherwise, defaults to `@example/quality`.

**Target Label**: `@example/payments`\
**Condition**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition `a`), the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/` and contains a directory named `generated`, `v2`, or `models` (conditions `b` and `c`/`d`/`e`), the team is `@example/sdk-tooling`. If the filename ends with `.py` (condition `f`), the team is `@example/core`. Otherwise, default to `@example/quality`.\
**Predicted Correctness**: True for paths meeting `a`, False for paths meeting `b`/`c`/`d`/`e` but not `a`, and True for `.py` files not in `a`/`b`/`c`/`d`/`e`.\

This ensures `@example/payments` takes precedence over other conditions, resolving conflicts where paths in `sdk/tests/payments/` were incorrectly assigned to `@example/core` or `@example/sdk-tooling`.

## CO06-002

The reusable skill is to prioritize the presence of a `generated` directory in the file path, which maps to the `@example/sdk-tooling` team. If no `generated` directory is found, the team is determined by whether the path starts with `sdk/tests/` (mapped to `@example/quality`), or whether it starts with `sdk/src/payments/` or `sdk/tests/payments/` (mapped to `@example/core`). If none of these conditions apply, the default team is `@example/payments`.

**Testable Condition**:\
If the path contains a directory component named `generated`, the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/core`. Otherwise, the team defaults to `@example/payments`.\

This rule resolves the example case by assigning the second path to `@example/quality` (since it starts with `sdk/tests/` but lacks `generated`), rejecting the submitted `@example/payments` label. The first path is correctly mapped to `@example/sdk-tooling` due to the `generated` directory.

## CO06-003

The revised skill assigns the correct team based on the path's structure, prioritizing specific patterns observed in the feedback. The target label is **@example/core** for paths in `sdk/tests/` that are not in `payments` directories, while other conditions handle `@example/sdk-tooling` and `@example/payments`.

**Condition**:\
If the path starts with `sdk/tests/` (condition **b**) and is not in a `payments` directory (i.e., does not satisfy **a**), assign `@example/core`.\
Else if the path includes both `generated` (condition **c**) and `models` (condition **e**) directories at any depth, assign `@example/sdk-tooling`.\
Else if the path is in `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign `@example/payments`.\
Else, default to `@example/quality`.\

**Predicted Correctness**:\
This rule aligns with the observed feedback, correctly assigning `@example/core` to paths in `sdk/tests/` (excluding `payments`), `@example/sdk-tooling` to `generated/models` structures, and `@example/payments` to explicit `payments` directories. Remaining cases fall back to `@example/quality`.\

**Uncertainty**:\
Paths in `sdk/src/payments/` are now explicitly assigned to `@example/payments`, but the original feedback indicated some such paths should be `@example/core`. This discrepancy remains unresolved without further examples.

## CO06-004

The target label is **@example/sdk-tooling**. The condition is:\
**If the path starts with `sdk/src/payments/`**, assign to `@example/payments`. **If the path starts with `sdk/tests/payments/`**, assign to `@example/quality`. **If any directory component is `generated`, `v2`, or `models`** and the path does **not** start with `sdk/tests/`, assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`.\

**Predicted correctness**:\
- **True** for paths under `sdk/src/` with `generated`, `v2`, or `models` (excluding those under `sdk/tests/`) and not starting with `sdk/src/payments/`.\
- **False** for paths under `sdk/tests/payments/` (condition 2 overrides) or `sdk/src/payments/` (condition 1 overrides).\

**Uncertainty**:\
Paths with `models` but no `generated`/`v2` (e.g., `sdk/src/orders/models/...`) remain ambiguous. The rule assumes `models` alone triggers `@example/sdk-tooling`, but cross_feedback examples contradict this. Ambiguity persists for paths under `sdk/tests/` not explicitly tied to `payments` (e.g., `sdk/tests/orders/models/...`).\

---\
The revised rule prioritizes explicit `sdk/src/payments/` and `sdk/tests/payments/` paths to resolve conflicts. The `generated`, `v2`, or `models` condition is applied only to non-test paths, aligning with cross_feedback examples. However, the ambiguity around standalone `models` directories and non-`payments` test paths remains unresolved.

## CO06-005

The target label is **@example/core** for paths containing `generated`, `v2`, or `models` **only if** the file is a `.py` and not in a payments directory. Otherwise, **@example/quality** is applied. For non-.py files in `sdk/src/payments/` or `sdk/tests/payments/`, **@example/payments** is used. .py files in non-payments directories default to **@example/sdk-tooling**.

**Condition:**\
1. If the path contains `generated`, `v2`, or `models` **and** the file is a `.py` **and** not in a payments directory → **@example/core**.\
2. Else, if the path starts with `sdk/tests/payments/` and the file is **not** a `.py` → **@example/payments**.\
3. Else, if the path starts with `sdk/src/payments/` → **@example/payments**.\
4. Else, if the file ends with `.py` → **@example/sdk-tooling**.\
5. Else → **@example/core**.\

**Predicted correctness:**\
- **@example/quality** is **excluded** for paths with `generated`, `v2`, or `models` (due to conflicting evidence).\
- **@example/payments** is confirmed for non-.py files in `sdk/src/payments/` or `sdk/tests/payments/`.\
- **@example/sdk-tooling** is confirmed for .py files in non-payments directories.\
- **@example/core** is confirmed for .py files in non-payments directories with `generated`, `v2`, or `models`, and for all other cases.\

**Uncertainty:**\
The interaction between `generated`, `v2`, or `models` and payments directories remains unresolved for .py files. The presence of `generated` in non-payments directories with .py files now maps to **@example/core**, contradicting the original rule. The revised condition prioritizes `.py` files in non-payments directories over `generated`, `v2`, or `models` for **@example/core**, but this may not generalize to all cases.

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
