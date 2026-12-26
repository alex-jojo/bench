# L1 Skill Library

## CO05-001



**Revised Skill:**  
The correct team is determined by the presence of specific directories in the path. If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a** is true), the team is **@example/payments** **only if** the path does **not** contain any of the directories `generated`, `models`, or `v2` (conditions **c**, **e**, or **d**). If **any** of these directories are present in the path (at any depth), the team is **@example/sdk-tooling** instead. For paths **not** starting with `sdk/src/payments` or `sdk/tests/payments`, the presence of `generated`, `models`, or `v2` (conditions **c**, **e**, or **d**) also assigns **@example/sdk-tooling**, while other paths default to **@example/core** or **@example/quality** based on unspecified rules.  

**Target Label:** `@example/sdk-tooling`  
**Condition on Public Facts:**  
- If the path starts with `sdk/src/payments` or `sdk/tests/payments` **AND** contains `generated`, `models`, or `v2` (conditions **a** AND (**c** OR **d** OR **e**)), the team is **@example/sdk-tooling**.  
- If the path starts with `sdk/src/payments` or `sdk/tests/payments` **AND** does **not** contain `generated`, `models`, or `v2`, the team is **@example/payments**.  
- If the path contains `generated`, `models`, or `v2` (conditions **c**, **d**, or **e**) **and does not** start with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/sdk-tooling**.  
- Otherwise, the team defaults to **@example/core** or **@example/quality** (uncertain).  

**Predicted Correctness:**  
- For paths matching the first two conditions (e.g., `sdk/tests/payments/v2/generated/...`), **@example/sdk-tooling** is correct.  
- For paths starting with `sdk/src/payments`/`sdk/tests/payments` **without** `generated`, `models`, or `v2`, **@example/payments** is correct.  
- For paths with `generated`, `models`, or `v2` **outside** `payments`, **@example/sdk-tooling** is correct.  
- Uncertainty remains for paths not covered by these rules (e.g., `sdk/tests/orders/v2/generated/...` in cross_feedback, where **@example/payments** was correct despite `generated`/`v2`).  

**Uncertainties:**  
- The case `sdk/tests/orders/v2/generated/...` (cross_feedback) contradicts the rule, as it contains `generated`/`v2` but was correctly labeled **@example/payments**. This suggests the rule may not fully capture all exceptions.  
- No clear pattern links `@example/core` or `@example/quality` to specific conditions in the provided data.

## CO05-002



**Skill:**  
If a file's path contains both `generated` and `v2` directories at any depth, assign it to **@example/sdk-tooling**. Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to **@example/payments** or **@example/quality** respectively. If none apply, use **@example/core** as the default.  

**Testable Condition:**  
A file path that includes **both** `generated` and `v2` directories (regardless of depth) **and** does not start with `sdk/tests/` should be labeled **@example/sdk-tooling**. If this rule is violated (e.g., a path with `generated` and `v2` is labeled `@example/payments`), it is incorrect.  

**Example Application:**  
For the path `sdk/src/payments/v2/generated/codecs/refund_codec.ts`, the presence of `generated` and `v2` triggers **@example/sdk-tooling**, overriding the `payments` directory rule. This explains why the submission of `@example/payments` was marked incorrect.

## CO05-003



**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the correct label is **@example/payments**. This takes precedence over other conditions.  

**Testable Condition:**  
When **a** is true (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the correct label is **@example/payments**. If a submission claims **@example/quality** in this case, it is **incorrect**.  

**Counterexample Check:**  
- A path like `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **a** (starts with `sdk/tests/payments/`), so **@example/payments** is correct. A submission of **@example/quality** here is invalid.  
- If a path meets **a** but is labeled **@example/core**, that would also be incorrect, as **a** explicitly maps to **@example/payments**.  

**Unresolved Alternatives:**  
If **a** is false but **b** (starts with `sdk/tests/`) is true, or **c/d/e** (generated/v2/models) are present, further rules may apply, but **a** is prioritized when true.

## CO05-004



The skill determines the owning team based on the file path's structure:  
1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`** (immediate directory after `sdk/src/` or `sdk/tests/` is `payments`), assign to **@example/payments**.  
2. **If the path starts with `sdk/tests/`** (but not under `payments`), assign to **@example/quality**.  
3. **If any directory in the path contains `generated`, `v2`, or `models`**, assign to **@example/sdk-tooling**.  
4. **Otherwise**, assign to **@example/core**.  

This prioritizes `payments` first, then `tests` for quality, followed by generated/v2/models for tooling, with `core` as the default. The example submission incorrectly labeled a `payments` path as `sdk-tooling`, violating the first rule.

## CO05-005



The reusable skill is:  
**If a file is in the `sdk/tests/` directory (b is true), not in `payments` (a is false), and contains a `models`, `v2`, or `generated` directory (c, d, or e is true) with a `.py` file (f is true), then it is owned by `@example/core`.**  

**Otherwise**, if it is in `sdk/tests/` (b) but not in `payments` (a), and **does not** meet the above criteria (e.g., lacks `models`, `v2`, `generated`, or is not a `.py` file), it is owned by `@example/quality`.  

**If a file is in `payments` (a is true), it is owned by `@example/payments`.**  

**All other cases** default to `@example/sdk-tooling`.  

This rule aligns with the example, where the path met `b` (tests), not `a` (not payments), and had `e` (models) and `f` (`.py`), leading to `@example/core`.

## CO05-006



**Skill:** If the path starts with `sdk/tests/` (condition b) and contains both `generated` (condition c) and `v2` (condition d) directories, assign the label `@example/payments`. Otherwise, evaluate subsequent conditions or use the default.  

**Rationale:**  
The example path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies conditions **b** (starts with `sdk/tests/`), **c** (contains `generated`), and **d** (contains `v2`). The correct label `@example/payments` aligns with this pattern, suggesting that files in `sdk/tests/` with `generated` and `v2` directories are managed by the payments team. This rule avoids overgeneralizing to other teams (e.g., `@example/quality` might handle non-generated tests) and accounts for versioning (`v2`) and auto-generated code (`generated`) specific to payments infrastructure.  

**Testable Condition:**  
If a path starts with `sdk/tests/` **AND** contains both `generated` and `v2` directories, the label `@example/payments` is correct. Rejection would apply only if this condition is met but the label differs.

## CO05-007



**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`. If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Otherwise, default to `@example/core`.  

**Testable Condition:**  
For a file path, evaluate in order:  
1. If it starts with `sdk/tests/`, label as `@example/quality` (correct if true).  
2. If any directory component is `generated`, `v2`, or `models`, label as `@example/sdk-tooling` (correct if true).  
3. If the directory after `sdk/src/` or `sdk/tests/` is `payments`, label as `@example/payments` (correct if true).  
4. Default to `@example/core` if none apply.  

**Validation:**  
- `sdk/tests/orders/v1/generated/models/dispatch.test.ts` → starts with `sdk/tests/` → `@example/quality` (matches the example).  
- `sdk/src/payments/order.py` → `payments` under `sdk/src/` → `@example/payments`.  
- `sdk/src/models/order.py` → contains `models` → `@example/sdk-tooling`.  
- `sdk/core/utils.py` → none of the conditions → `@example/core`.

## CO05-008



**Revised Skill:**  
The target label is **@example/sdk-tooling** if the file path contains `generated`, `v2`, or `models` **and** is under `sdk/src/payments` or `sdk/tests/payments`. If the path contains `generated`, `v2`, or `models` **but is not under** `payments`, assign **@example/core**. If the path starts with `sdk/tests/` but is **not** under `payments` and **does not** contain `generated`, `v2`, or `models`, assign **@example/quality**. Default to **@example/core** otherwise.  

**Predicted Correctness:**  
- **@example/sdk-tooling** is assigned only to paths **within `payments` directories** that contain `generated`, `v2`, or `models`.  
- **@example/core** is assigned to paths with `generated`, `v2`, or `models` **outside** `payments`, or to unclassified paths.  
- **@example/quality** applies to `sdk/tests/` paths **not under payments** and **without** `generated`, `v2`, or `models`.  
- **@example/core** remains the fallback for all other cases.  

**Uncertainty:**  
The rule assumes that `generated`, `v2`, or `models` in **non-payments directories** (e.g., `sdk/tests/orders/v2/generated/...`) should be assigned to **@example/core**, but counterexamples (e.g., `sdk/tests/orders/v2/generated/...` marked as incorrect) suggest ambiguity. These cases may belong to **@example/quality** or **@example/sdk-tooling** depending on context, though no definitive evidence resolves this conflict.
