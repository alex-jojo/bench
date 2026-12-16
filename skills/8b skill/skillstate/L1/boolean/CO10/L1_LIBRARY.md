# L1 Skill Library

## CO10-001

The correct team is determined by prioritizing the presence of `payments` in the directory structure (`sdk/src/payments/` or `sdk/tests/payments/`), which directly maps to `@example/payments`. If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), it maps to `@example/quality`. If the path contains `generated`, `v2`, or `models` (at any depth), it maps to `@example/sdk-tooling`. Otherwise, the default is `@example/core`.

**Skill:**\
If the path satisfies **a** (payments directory), assign `@example/payments`.\
Else if the path satisfies **b** (tests directory), assign `@example/quality`.\
Else if the path contains **c**, **d**, or **e** (generated, v2, models), assign `@example/sdk-tooling`.\
Else, assign `@example/core`.\

This rule excludes `@example/core` for paths in `sdk/src/payments/` or `sdk/tests/`, and prioritizes `@example/payments` over `@example/quality` when both could apply.

## CO10-002

The submitted label "@example/payments" was incorrect for both paths. The first path includes a `generated` directory (condition **c**), which maps to the `@example/sdk-tooling` team. The second path starts with `sdk/tests/payments` (condition **a**), which would normally map to `@example/payments`, but the correct label is false. This suggests that **condition a** (payments directory) is not reliably tied to the payments team. Instead, the presence of `generated` (condition **c**) should override other conditions.

**Skill:** If the path contains `generated` (condition **c**), the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests` and the next directory is `payments` (condition **a**), the team is `@example/payments`. If neither applies, default to `@example/core`.

This rule avoids assigning `@example/payments` to paths with `generated` or other conflicting conditions.

## CO10-003

The skill is to determine the team based on the path's structure. If the path is in a `payments` directory (immediately after `sdk/src/` or `sdk/tests/`), assign to `@example/payments`. If the path starts with `sdk/tests/`, assign to `@example/quality`. If the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`. This prioritizes `payments` over `tests` and `generated`/`v2`/`models` over `tests`, ensuring consistency across paths.

## CO10-004

The correct team is not `@example/sdk-tooling` if the path starts with `sdk/tests` (condition b) or contains a directory named `generated` (condition c). This rule explains why all three submitted labels were incorrect: each path triggered either condition b or c, ruling out `@example/sdk-tooling`.

**Skill:**\
If the path satisfies **condition b** (starts with `sdk/tests`) or **condition c** (contains `generated`), then the team is not `@example/sdk-tooling`.\

This testable condition aligns with the observed cases, where the submitted label was incorrect due to these conditions being true.

## CO10-005

The skill is to assign the team `@example/core` if the path contains a directory named `generated`, and no earlier conditions (like `payments` or `tests`) are met. This is derived from the example where the path `sdk/src/orders/v1/generated/models/dispatch.ts` triggered the `generated` condition, leading to the correct label `@example/core`. The rule prioritizes conditions in order, ensuring `generated` only applies when higher-priority conditions (e.g., `payments`, `tests`) are not satisfied.

**Testable Condition:**\
If the path contains a directory named `generated` (condition `c`) and does not start with `sdk/tests/` (condition `b`) or have a directory named `payments` immediately after `sdk/src/`/`sdk/tests/` (condition `a`), then assign `@example/core`. Otherwise, evaluate subsequent conditions or default to `@example/sdk-tooling`.

## CO10-006

The reusable skill is to determine the team based on whether the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, which directly maps to the `@example/payments` team. This rule prioritizes the `payments` module directory structure, ensuring ownership is assigned to the payments team for files within that scope. Other conditions (like `v2`, `generated`, or `.py` files) are secondary and do not override this primary rule.

**Testable Condition**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. Otherwise, evaluate secondary conditions (e.g., `v2`, `generated`, or `.py` files) or default to other teams. This rule aligns with the observed correct label for paths in the `payments` directory.

**Rejection**: This rule excludes `@example/payments` for paths not in the `payments` directory, but the correct label for such paths would depend on other conditions or defaults.

## CO10-007

The skill is: If the path starts with `sdk/tests/`, the team is `@example/quality`.

This condition is supported by the observations where both correct labels were `@example/quality` for paths beginning with `sdk/tests/`. While other conditions (like `a` or `c/d/e`) might apply in different contexts, this rule specifically captures the pattern where test files in the `sdk/tests/` directory are assigned to the quality team.

## CO10-008

The reusable skill is to determine the team based on the presence of the directory `payments` immediately following `sdk/src/` or `sdk/tests/` in the file path. If this condition is met, the team is **@example/sdk-tooling**. This rule aligns with the observed correct labels for all four paths, as they all contain `payments` in the directory structure. Other conditions (e.g., `generated`, `v2`, or `sdk/tests/`) are secondary and do not override this primary rule.

**Testable Condition:**\
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (fact **a**), then the team is **@example/sdk-tooling**. This rule prioritizes paths under `payments` in the SDK source or test directories, assigning them to the SDK tooling team.
