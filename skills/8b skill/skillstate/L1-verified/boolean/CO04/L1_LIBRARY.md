# L1 Skill Library

## CO04-001

The reusable skill is to determine the team based on the directory structure. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. This rule overrides other conditions (like `v1` or `generated` directories) because the presence of `payments` immediately after `sdk/src` or `sdk/tests` explicitly identifies the module. The incorrect submission of `@example/core` in the example highlights that files in `payments/` directories belong to the payments team, not core.

**Testable condition:**\
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, then the team is `@example/payments`. This rule applies regardless of deeper directories like `v1`, `generated`, or filenames.

## CO04-002

The skill is to prioritize the presence of directories named `generated`, `v2`, or `models` in the path, which indicates the file belongs to the SDK tooling team. This overrides the default payment module assignment when these directories are present.

**Testable Condition:**\
If the path contains any directory named `generated`, `v2`, or `models` (regardless of depth), assign the team `@example/sdk-tooling`. This rule takes precedence over other conditions like `a` (payment module) or `b` (tests). The filename's suffix (`.py`) and other factors are irrelevant.

**Rationale:**\
The example path (`sdk/src/payments/v2/generated/models/refund.py`) includes `v2`, `generated`, and `models` directories, which strongly suggest SDK tooling (e.g., code generation, versioning, or model definitions). The incorrect label `@example/payments` highlights that the payment module rule (`a`) is not sufficient in this case, as the file's structural context (tooling-specific directories) overrides it. This skill ensures tooling-related files are correctly routed to the appropriate team.

## CO04-003

The skill is to determine the team based on the priority of conditions:\
1. If the path satisfies **condition a** (payments directory immediately after `sdk/src/` or `sdk/tests/`), assign `@example/payments`.\
2. If not, check **condition b** (path starts with `sdk/tests/`), assign `@example/quality`.\
3. If neither, check **condition c/d/e** (any occurrence of `generated`, `v2`, or `models` at any depth), assign `@example/sdk-tooling`.\
4. Default to `@example/core` if none of the above apply.\

**Testable Condition**:\
If the path matches `sdk/src/payments/` or `sdk/tests/payments/` (condition a), the team is `@example/payments`. Otherwise, if it starts with `sdk/tests/` (condition b), the team is `@example/quality`. If it contains `generated`, `v2`, or `models` (condition c/d/e), the team is `@example/sdk-tooling`. All other paths default to `@example/core`.\

**Rejection**: The label `@example/quality` is incorrect for paths that satisfy condition a or c/d/e, as these conditions take precedence.

## CO04-004

The revised skill determines the team based on the following conditions in order:\

1. **Condition a**: If the path is in a directory named `payments` immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), the team is **@example/payments**.\
2. **Condition b**: If the path starts with `sdk/tests/`, the team is **@example/quality**.\
3. **Conditions c/d/e**: If the path contains any directory named `generated`, `v2`, or `models` (at any depth), the team is **@example/sdk-tooling**.\
4. **Default**: If none of the above apply, the team is **@example/core**.\

**Target label**: The label is determined by the first matching condition.\

**Predicted correctness**:\
- For paths in `sdk/tests/payments/` (e.g., `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`), **@example/payments** is correct.\
- For paths in `sdk/tests/` but not in `payments/` (e.g., `sdk/tests/orders/v1/generated/models/test_dispatch.py`), **@example/quality** is correct.\
- For paths with `generated`, `v2`, or `models` (e.g., `sdk/tests/orders/v1/generated/models/test_dispatch.py`), **@example/sdk-tooling** is correct.\
- For other paths (e.g., `sdk/src/payments/v1/custom/codecs/test_refund_codec.py`), **@example/payments** is correct.\

**Uncertainty**: The rule does not explicitly handle cases where multiple conditions (e.g., `generated` and `payments`) overlap, but the current order ensures the most specific condition (a) takes precedence.\

**Revised skill**:\
The target label is **@example/quality** for paths starting with `sdk/tests/` (condition b), which overrides conditions c/d/e. The previous rule incorrectly applied c/d/e to paths in `sdk/tests/` due to a misordered check. The corrected order ensures condition b (sdk/tests/) takes precedence over c/d/e, aligning with the observed feedback.\

**Predicted correctness**:\
- For `sdk/tests/orders/v1/generated/models/test_dispatch.py`, **@example/quality** is correct (condition b overrides c/d/e).\
- For `sdk/tests/orders/v2/generated/models/dispatch.test.ts`, **@example/quality** is correct (condition b overrides c/d/e).\
- For `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, **@example/quality** is correct (condition b applies).\

**Uncertainty**: Cases where `generated`, `v2`, or `models` appear in paths under `sdk/tests/` are now explicitly handled by condition b, resolving prior conflicts.

## CO04-005

The reusable skill is to determine ownership based on the directory structure. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the file belongs to the `@example/payments` team. This rule prioritizes the immediate `payments` directory after `sdk/src/` or `sdk/tests/`, overriding deeper subdirectories like `v2`, `generated`, or `models`. The filename extension (e.g., `.py`, `.ts`) or other nested directories do not affect this decision.

**Testable Condition:**\
If the path satisfies condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), then the team is `@example/payments`. This rule is validated by the observed trajectories where all correct labels align with this condition.

## CO04-006

The revised skill prioritizes the presence of the `payments` directory (condition a) over the `sdk/tests/` prefix (condition b), as counterexamples show that paths under `sdk/tests/payments/` are correctly assigned to `@example/payments` rather than `@example/quality`. When the path includes `generated`, `v2`, or `models` (conditions c, d, e), it defaults to `@example/sdk-tooling`. The final rule ensures consistency by assigning `@example/sdk-tooling` as the fallback for paths not matching the other conditions.

**Target Label**: `@example/payments`\
**Condition**:\
- If the path is under `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign `@example/payments`.\
- Else, if the path starts with `sdk/tests/` (condition b), assign `@example/quality`.\
- Else, if the path includes `generated`, `v2`, or `models` (conditions c, d, e), assign `@example/sdk-tooling`.\
- Default to `@example/sdk-tooling`.\

**Predicted Correctness**:\
- The rule aligns with the in_bucket example (`sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality`) and handles counterexamples by prioritizing `payments` directories and `generated/v2/models` paths. Remaining uncertainty exists for paths that fall under `sdk/tests/` but lack `generated/v2/models` and are not in `payments`.

## CO04-007

The target label is **@example/payments** when the path is in a `payments` directory (immediately after `sdk/src/` or `sdk/tests/`). Otherwise, the team is **@example/quality** if the path starts with `sdk/tests/` and ends with `.test`. If the path starts with `sdk/tests/` but does not end with `.test`, or contains `generated`, `v2`, `models`, or ends with `.py`, the team is **@example/sdk-tooling**. The default is **@example/sdk-tooling** for all other paths.\

**Condition**:\
1. If the path is in a `payments` directory (rule a), assign to `@example/payments`.\
2. Else, if the path starts with `sdk/tests/` and ends with `.test`, assign to `@example/quality`.\
3. Else, if the path starts with `sdk/tests/` or contains `generated`, `v2`, `models`, or ends with `.py`, assign to `@example/sdk-tooling`.\
4. Default to `@example/sdk-tooling` for all other paths.\

**Predicted Correctness**:\
- **@example/payments** is confirmed for paths in `payments` directories (e.g., `sdk/src/payments/...`).\
- **@example/quality** is confirmed for test files ending with `.test` in `sdk/tests/`.\
- **@example/sdk-tooling** is confirmed for non-test files in `sdk/tests/`, generated code, `v2`, `models`, and `.py` files.\
- **Uncertainty**: Paths in `sdk/tests/` without `.test` extensions but not matching rule 3 (e.g., `sdk/tests/orders/...`) may ambiguously fall under `@example/sdk-tooling` or `@example/quality`, but the evidence does not clarify this.\

**Revised Skill**:\
The revised rule prioritizes `payments` directories explicitly, ensures test files ending with `.test` are assigned to `@example/quality`, and applies `@example/sdk-tooling` to other cases. Counterexamples (e.g., `sdk/src/payments/v2/generated/models/refund.py`) are resolved by enforcing rule a first. The ambiguity in non-test files in `sdk/tests/` remains unresolved due to insufficient data.
