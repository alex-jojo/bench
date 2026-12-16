# L1 Skill Library

## CO09-001

The target label is **@example/quality**. The condition is:\
- If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.\
- Else, if the path starts with `sdk/tests/`, assign to `@example/quality`.\
- Else, if any directory component is `generated`, assign to `@example/sdk-tooling`.\
- Else, default to `@example/core`.\

**Predicted correctness**:\
- The revised rule prioritizes `payments` directories in `sdk/src/` and `sdk/tests/` paths, resolving counterexamples where `sdk/tests/payments/` was misclassified as `@example/core`.\
- The `sdk/tests/` check now precedes `generated` directories, ensuring paths like `sdk/tests/orders/v2/generated/` are correctly assigned to `@example/quality` rather than `@example/sdk-tooling`.\
- `@example/core` remains the default for paths not matching any prioritized conditions.\

**Uncertainty**:\
- Paths with overlapping conditions (e.g., `sdk/tests/payments/generated/`) remain ambiguous. The rule explicitly resolves such cases by prioritizing `payments` directories, but the correctness of this prioritization depends on the absence of additional constraints.\
- The first cross_feedback entry (`sdk/tests/payments/v1/...`) contradicts the rule’s logic, suggesting potential ambiguities in the `payments` directory’s scope or the correctness of the submitted label.\

This rule aligns with observed cases where `sdk/tests/` paths require explicit assignment to `@example/quality`, while avoiding over-prioritization of `generated` directories.

## CO09-002

**Revised Skill**:\
The target label is **@example/payments** when the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`). If the path starts with `sdk/tests/` but not `payments`, the team is **@example/quality**. If the path contains `models` or `v2` (at any depth), the team is **@example/core**. Otherwise, the team is **@example/sdk-tooling**.\

**Predicted Correctness**:\
The revised rule aligns with observed cases where paths explicitly in `payments` directories (e.g., `sdk/src/payments/`, `sdk/tests/payments/`) are assigned to `@example/payments`, while test files outside `payments` are assigned to `@example/quality`. It correctly excludes `@example/payments` for non-payment test files and core directories, and defaults to `@example/sdk-tooling` for ambiguous paths.\

**Uncertainty**:\
The rule assumes that all paths with `models` or `v2` are core, but cases involving `generated` directories or mixed directory structures (e.g., `payments/v2/generated/`) remain ambiguous. The presence of `generated` directories in the cross_feedback examples suggests the need for explicit handling, but the current rules do not address this.

## CO09-003

The target label is determined by evaluating the path against the following ordered conditions:\
1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.\
2. **Condition b**: If the path starts with `sdk/tests/`, the team is `@example/quality`.\
3. **Condition c**: If the path contains a directory named `generated` (at any depth), the team is `@example/sdk-tooling`.\
4. **Default**: If none of the above apply, the team is `@example/core`.\

**Predicted correctness**:\
- **Condition a** takes precedence over `generated` directories, ensuring files in `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` even if they include `generated`.\
- **Condition b** overrides `generated` for `sdk/tests/` paths, assigning them to `@example/quality`.\
- **Condition c** applies only when no higher-priority conditions are met.\

This structure aligns with cross-feedback examples (e.g., `sdk/src/payments/v1/generated/...` → `@example/payments`, `sdk/tests/orders/v2/generated/...` → `@example/quality`) and resolves ambiguities in the original rule.\

**Uncertainty**:\
- The behavior of `generated` directories in paths that do not match `a`, `b`, or `c` (e.g., `sdk/src/models/generated/...`) remains unobserved.\
- The default team (`@example/core`) is not tested in the provided data.

## CO09-004

The team is determined by checking if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If so, the team is `@example/payments`. If not, check if the path starts with `sdk/tests/` (team `@example/quality`). If neither, check for the presence of `generated`, `v2`, or `models` in any directory (team `@example/sdk-tooling`). If none of these conditions apply, default to `@example/core`.

**Skill:**\
If the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. Otherwise, if it starts with `sdk/tests/`, assign to `@example/quality`. If any directory in the path is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`. Default to `@example/core` if none of these conditions are met.

**Testable Condition:**\
The team is `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. This condition overrides other rules due to its priority in the evaluation order.

## CO09-005

The skill is to assign the label **@example/core** when the path starts with `sdk/tests/` or contains directories named `generated`, `v2`, or `models`. Otherwise, if the directory is `payments` or the filename ends with `.py`, assign **@example/payments**. If none of these conditions are met, default to **@example/quality**. This rule aligns with the observed cases where both paths triggered the core team due to `sdk/tests/` and `v2/models` directories, respectively.

## CO09-006

**Target Label**: `@example/payments`\
**Condition**:\
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign to `@example/payments`.\
2. Else, if the path starts with `sdk/tests/payments/` (condition b), assign to `@example/payments`.\
3. Else, if any directory component is `models` (condition e), assign to `@example/quality`.\
4. Else, if any directory component is `v2` (condition d), assign to `@example/core`.\
5. Else, if any directory component is `generated` (condition c), assign to `@example/sdk-tooling`.\
6. Else, default to `@example/core`.\

**Predicted Correctness**:\
- **True** for paths in `sdk/src/payments/` or `sdk/tests/payments/` (e.g., `sdk/src/payments/v1/...` → `@example/payments`).\
- **True** for paths with `models` (e.g., `sdk/tests/models/...` → `@example/quality`).\
- **True** for paths with `v2` but no `models` (e.g., `sdk/tests/orders/v2/...` → `@example/core`).\
- **False** for paths with `v2` and `models` (e.g., `sdk/tests/orders/v2/models/...` → ambiguous, as `models` overrides `v2`).\

**Uncertainty**:\
- Paths with overlapping conditions like `v2` and `models` are ambiguous.\
- Paths in `sdk/tests/payments/` but not explicitly in `sdk/src/payments/` may still require clarification.

## CO09-007

The reusable skill is: **If the path starts with `sdk/tests/` (condition b), then the team is `@example/quality`**. This rule aligns with the two observed cases where paths under `sdk/tests/` (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) were correctly labeled as `@example/quality`. The rule prioritizes condition b over other conditions (a, c, d, e, f) and explicitly maps `sdk/tests/`-prefix paths to the quality team, resolving ambiguity in the provided trajectories.

## CO09-008

The skill is to assign the label `@example/sdk-tooling` when the file path contains a directory named `generated`. This rule aligns with both observations, where the presence of `generated` in the path (e.g., `sdk/src/orders/v1/generated/` and `sdk/tests/orders/v2/generated/`) overrides other conditions, ensuring the correct team ownership.

**Testable Condition**:\
If the path contains a directory component exactly named `generated` (fact `c`), then the label is `@example/sdk-tooling`. This rule prioritizes `c` over other conditions, ensuring consistency with the observed correct labels.

**Rejection**:\
This rule excludes `@example/quality` and `@example/payments` for paths with `generated`, even if other conditions (like `b` or `a`) are true. The default `@example/core` applies only if none of the conditions (including `c`) are met.
