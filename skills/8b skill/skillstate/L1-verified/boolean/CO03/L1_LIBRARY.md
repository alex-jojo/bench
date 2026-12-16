# L1 Skill Library

## CO03-001

The skill is: If the path satisfies condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), then the correct team is `@example/payments`. This rule overrides other conditions and resolves the label when **a** is true.

**Testable condition**: When the path matches `sdk/src/payments/` or `sdk/tests/payments/` (ignoring deeper `payments` directories), the team is `@example/payments`. This rule is validated by the observation where the path `sdk/src/payments/v1/generated/models/refund.ts` satisfied **a** but was incorrectly labeled as `@example/core`. The rejection of `@example/core` confirms that **a** directly maps to `@example/payments`.

This skill is consistent with the structure of the path and the priority of condition **a** over other rules.

## CO03-002

The reusable skill is to prioritize checking for the presence of directories named `generated`, `v2`, or `models` in the path. If any of these directories exist at any depth, the file belongs to the **@example/quality** team. If not, check if the path starts with `sdk/src/payments` (assigning to **@example/payments**), then `sdk/tests` (assigning to **@example/sdk-tooling**), and default to **@example/core** otherwise. This rule overrides the `payments` directory if generated code or versioned directories are present, as these often indicate test infrastructure or code generation tools.

**Testable condition**:\
If the path contains `generated`, `v2`, or `models` as a directory component, the team is **@example/quality**. Otherwise, if the path starts with `sdk/src/payments`, the team is **@example/payments**. If the path starts with `sdk/tests`, the team is **@example/sdk-tooling**. Default to **@example/core** if none of the above apply.

## CO03-003

The revised skill prioritizes conditions based on the presence of `generated`, `v2`, or `models` in the path (condition c/d/e) over payment-related directories (condition a). This aligns with the observed correct labels in cross_feedback examples where such paths were misclassified under `@example/payments`. The updated conditions ensure that generated/model files are assigned to `@example/sdk-tooling`, even if they reside in payment directories.

**Target Label:** `@example/sdk-tooling`\
**Condition:** If the path contains `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`.\
**Predicted Correctness:** True for paths with `generated`, `v2`, or `models` (e.g., `sdk/src/payments/v2/generated/...`), false for other paths.\

**Uncertainty:** The exact correct label for paths in `sdk/src/payments/` without `generated`, `v2`, or `models` remains ambiguous due to limited examples.

## CO03-004

The target label is **@example/core**. The condition is: **If any directory component is `generated`, `v2`, or `models` (regardless of depth), or the filename ends with `.py`, assign to `@example/core`**. This prioritizes core utilities (e.g., generated code, models, Python files) over payments or quality.

**Predicted correctness**:\
- For paths with `generated`, `v2`, `models`, or `.py` in the directory (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`), the label **@example/core** is correct.\
- For paths in `sdk/src/payments/` or `sdk/tests/payments/` (immediate directory only), the label **@example/payments** applies.\
- For paths in `sdk/tests/` (but not under `payments`), **@example/quality** is correct.\
- All other paths default to **@example/sdk-tooling**.\

**Uncertainty**:\
The original rule's condition for payments (`a`) was too broad, as it included subdirectories like `v2` or `generated`. The revised condition ensures core teams handle these subdirectories first, avoiding conflicts with payments. However, the exact boundary between "immediate payments" and subdirectories remains ambiguous.

## CO03-005

The reusable skill is to determine the team based on the presence of a directory named `models` in the path. If such a directory exists, the team is `@example/core`. This rule aligns with the provided observation where the path includes `models`, leading to the correct label `@example/core`. The condition is testable and directly maps to the observed outcome.

**Skill:**\
If the path contains a directory named `models` (fact `e`), assign the team `@example/core`. Otherwise, evaluate subsequent conditions.

## CO03-006

The reusable skill is determined by checking if the path starts with `sdk/src/payments/` (condition **a**) or includes the directory `generated` (condition **c**) and the filename ends with `.py` (condition **f**). If either condition is met, the team is **@example/payments**. This rule aligns with the two observations, where the first path matches **a** and the second matches **c** and **f**. The conditions are prioritized in order, and the default (if none apply) would map to another team.

**Testable Condition:**\
If **a** is true **or** (**c** and **f**) are true, then the label is **@example/payments**.\
This rule excludes the submitted label only when neither condition is met, ensuring correctness for the observed cases.

## CO03-007

The revised skill prioritizes checking for `sdk/tests/` first to assign to `@example/quality`, then checks for `generated` directories to assign to `@example/payments`, followed by `models` or `v2` to assign to `@example/core`, and defaults to `@example/payments`. This aligns with the evidence that paths in `sdk/tests/` with `generated` or `models` are often assigned to `@example/sdk-tooling` or `@example/core`, but the original rule's priority order caused contradictions.

**Target Label**: `@example/payments`\
**Condition**:\
1. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`.\
2. Else, if the path contains `generated` (condition c), assign to `@example/payments`.\
3. Else, if the path contains `models` (e) or `v2` (d), assign to `@example/core`.\
4. Default to `@example/payments`.\

**Predicted Correctness**:\
- True for paths in `sdk/tests/` (quality), `generated` (payments), or `models/v2` in non-test contexts (core).\
- False for paths in `sdk/tests/` without `models/v2` (quality).\
- Uncertainty remains for paths with `v2` in non-payments modules (core vs. quality).\

The revised rule resolves contradictions by prioritizing `sdk/tests/` first, ensuring test-related paths are assigned to `@example/quality` unless they contain `models`/`v2` (core) or `generated` (payments). Paths with `v2` in non-test modules remain ambiguous between `@example/core` and `@example/payments`.

## CO03-008

The target label is `@example/sdk-tooling`. The revised condition is: if the path starts with `sdk/tests/` (fact **b**) and contains a directory named `v2` (fact **d**) at any depth, then the team is `@example/sdk-tooling`. This rule explicitly prioritizes `v2` in test directories over other versioning or directory structures.

**Predicted Correctness**: True for paths in `sdk/tests/` with `v2` (e.g., `sdk/tests/payments/v2/...`), false for paths with `v1`, `generated`, `models`, or other non-`v2` structures in `sdk/tests/`. The rule now correctly differentiates `v2` test files from other test versions or directory types, aligning with cross-feedback examples where `v1` paths were assigned to `@example/core` or `@example/quality`.

Uncertainty remains for paths in `sdk/src/` or directories outside `sdk/tests/`, as these are not explicitly addressed by the rule. The condition avoids overgeneralizing previous assumptions about `generated` or `models` directories, which were shown to be irrelevant in this context.
