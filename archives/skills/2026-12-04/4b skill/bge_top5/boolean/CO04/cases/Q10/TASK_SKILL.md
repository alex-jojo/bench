<trajectory_skill id="H02">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not satisfy any of the specified conditions (a-e). The default team ownership is applied, which maps to `@example/core`. 

**Skill Induction**:  
The observations establish that when none of the conditions (a-e) are met, the default team (`@example/core`) is selected. However, the evidence does not rule out other possibilities (e.g., `@example/quality` could be valid in different contexts). This requires further testing with paths that explicitly trigger conditions (e.g., paths containing `payments`, `tests`, or `models` directories). 

**Instance-Specific Guidance**:  
- Paths with `payments` directories (e.g., `sdk/src/payments/...`) map to `@example/payments`.  
- Paths in `sdk/tests/...` map to `@example/quality`.  
- Paths with `models` or `generated` directories map to `@example/core` or `@example/sdk-tooling`, respectively.  
- `.ts` files (not `.py`) do not trigger condition f.  

**Unresolved Alternative**:  
The incorrect submission of `@example/quality` may hint at a possible overlap with `sdk/tests/...`, but the path here does not match that. Further examples are needed to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="H04">


The file path `sdk/src/orders/v2/generated/models/dispatch.ts` is evaluated as follows:

1. **Condition a**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
2. **Condition b**: The path does not start with `sdk/tests/` → **false**.  
3. **Condition c**: The path contains `generated` as a directory component → **true**.  

Since condition **c** is true, the team is determined by this rule. Based on the mapping of conditions to teams (unspecified explicitly, but inferred from the feedback), the correct label is **@example/sdk-tooling**.  

**Skill**:  
If a file path contains the directory `generated`, the team is `@example/sdk-tooling`. This rule applies when none of the earlier conditions (e.g., `payments`, `tests`, or `v2`) are satisfied.  

**Unresolved Alternative**:  
If the path contains `v2` or `models` (conditions d or e), the team might be `@example/core` or `@example/quality`, but these are untested in this case.  

**Instance-Specific Guidance**:  
Prioritize condition **c** (`generated`) over other conditions. If `generated` is present, assign `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H12">


The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies **condition c** (a directory component is exactly `generated`). Since this is the first true condition, the team is determined by this rule. 

**Key Insight**:  
The `generated` directory in the path (`orders/v1/generated`) triggers condition c. Based on the allowed labels and the feedback that the submitted `@example/quality` was incorrect, the correct team is likely **@example/sdk-tooling**, as `generated` often relates to tooling or infrastructure code in repositories.

**Skill**:  
If a file path contains a `generated` directory component, the team is **@example/sdk-tooling**. This is the first true condition when checking `a`, `c`, `d`, and `e` in order. Unresolved alternatives include whether `generated` might map to `@example/core` in some contexts, but the provided feedback rules out `@example/quality`.  

**Instance Guidance**:  
- `generated` → **@example/sdk-tooling** (confirmed by the first true condition).  
- `v2` or `models` would trigger other conditions, but they are not present here.  
- Feedback rules out `@example/quality`, so the correct label must be determined by the first true condition.
</trajectory_skill>

<trajectory_skill id="H17">


The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` meets the condition **c** (a directory component is exactly `generated`), which is the first true condition in the ordered evaluation. This directly maps to the team `@example/sdk-tooling`, confirming the correct label. 

**Skill:**  
The presence of a `generated` directory component (condition **c**) overrides other conditions and assigns the team `@example/sdk-tooling`. If `generated` is not present, check for `v2` (condition **d**) or `models` (condition **e**), but in this case, **c** is the decisive factor. 

**Instance-specific guidance:**  
- `generated` directories always map to `@example/sdk-tooling`.  
- `v2` or `models` may require further checks if **c** is absent.  
- The filename ending in `.py` (condition **f**) is irrelevant for team assignment in this context.  

**Unresolved alternative:**  
If `generated` is not present, the team could be `@example/core` (default), but this requires testing with other paths.
</trajectory_skill>

<trajectory_skill id="H19">


The correct team for the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is `@example/sdk-tooling`. This is determined by evaluating the conditions in the order **a**, **c**, and **b** (as inferred from the example feedback). Here's the breakdown:

1. **Condition a** (payments directory): Fails because the path does not contain `payments` after `sdk/src/` or `sdk/tests/`.
2. **Condition c** (generated, v2, models): Fails because none of these directories appear in the path.
3. **Condition b** (path starts with `sdk/tests/`): Succeeds, leading to the team `@example/sdk-tooling`.

**Skill Induction**:  
The path starting with `sdk/tests/` maps to `@example/sdk-tooling`, overriding other conditions. This suggests that tests in the `sdk/tests/` directory are owned by the `sdk-tooling` team. However, this contradicts the original rule that `sdk/tests/` maps to `@example/quality`, but the example explicitly confirms `@example/sdk-tooling` as correct. This implies a possible deviation in the condition ordering or team assignment logic.  

**Unresolved Alternatives**:  
- The conditions may be evaluated in a different order (e.g., `a`, `c`, `b`) rather than `a`, `b`, `c`.  
- The team assignment for `sdk/tests/` might be context-dependent (e.g., based on filename suffixes like `.py`).  

**Instance-Specific Guidance**:  
In this case, the team is determined by the `sdk/tests/` prefix, regardless of other conditions. This aligns with the example feedback, even if it deviates from the initial rule. Future cases should prioritize checking `sdk/tests/` first, followed by other conditions.
</trajectory_skill>