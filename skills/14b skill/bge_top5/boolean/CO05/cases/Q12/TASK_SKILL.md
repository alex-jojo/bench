<trajectory_skill id="H07">


### Skill for Future Cases

**Observation:**  
When a file path includes the directories `v2` and `models` and ends with `.py` (i.e., satisfies facts **d**, **e**, and **f**), it is assigned to `@example/sdk-tooling`. This is the first condition evaluated in the ordered set of rules.

**Supporting Trajectory:**  
- **H07:** Path `sdk/src/payments/v2/custom/models/refund.py` satisfies **d**, **e**, and **f**, triggering the first condition and resulting in label `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- If a path satisfies **a** (e.g., `sdk/src/payments/...`) and **f** (`.py`), it would map to `@example/payments` (Condition 2). However, this was not tested in the given example.  
- The presence of `generated` (fact **c**) or `sdk/tests/` (fact **b**) would trigger Condition 3 (`@example/quality`).  

**Instance-Specific Guidance:**  
Prioritize checking for the presence of `v2` and `models` in the path **before** evaluating `payments`-related directories or test files. This ensures correct assignment to `@example/sdk-tooling` for generated model files.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/`, assign `@example/core`.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.  
Otherwise, if the path contains `generated`, `v2`, or `models` at any depth **and** ends with `.py`, assign `@example/sdk-tooling`.  
Default to `@example/quality` if none of the above apply.

**Evidence from Trajectory H08:**  
- Path: `sdk/tests/orders/v1/custom/models/test_dispatch.py`  
- Starts with `sdk/tests/` → Condition `b` is true → Label `@example/core` (correct).  
- No `payments` directory after `sdk/src/` or `sdk/tests/`, so `a` is false.  
- Contains `models` (fact `e`) and ends with `.py` (fact `f`), but `b` was evaluated first and triggered the label.  

**Unresolved Alternatives:**  
- Could `generated`, `v2`, or `models` with `.py` files (facts `c`, `d`, `e`, `f`) override `b`? Not in this case, as `b` was evaluated first.  
- No evidence yet for `@example/quality` or `@example/sdk-tooling` in this instance.  

**Instance-Specific Guidance:**  
Prioritize `sdk/tests/` paths for `@example/core`. Only evaluate deeper conditions (e.g., `payments`, `generated`, `models`) if `b` is false.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If a file path starts with `sdk/tests/`, assign to `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H16:**  
- The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true), so it maps to `@example/quality`.  
- The presence of `generated` and `models` (conditions **c** and **e**) is irrelevant here because condition **b** is evaluated first.  

**Unresolved Alternatives:**  
- Files in `sdk/src/payments/` (condition **a**) or with `generated`/`models` (conditions **c**/**e**) would override this logic.  
- No evidence yet confirms how `v2` (condition **d**) interacts with other conditions.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. Use condition **a** for `@example/payments` and condition **c**/**e** for `@example/sdk-tooling`. Default to `@example/core` only when none apply.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill**: Files in `sdk/src` or `sdk/tests` with `generated`, `v2`, or `models` directories and ending in `.py` are owned by `@example/core`.  
**Evidence**: Trajectory H18 confirms this, as `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` was correctly labeled `@example/core`.  
**Unresolved**: Other combinations (e.g., `models` without `v2`) may also fall under this rule, but need further validation.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Induction

**Observations from Trajectory H20:**
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- Conditions evaluated:  
  - **a** (immediate directory after `sdk/src/` is `payments`) → **False** (directory is `orders`).  
  - **b** (path starts with `sdk/tests/`) → **False** (starts with `sdk/src/`).  
  - **c/d/e** (any depth has `generated`, `v2`, or `models`) → **False** (path has `v1`, not `v2`).  
- Default label applied (since all conditions fail).  

**Provisional Skill:**  
If a path does **not** meet condition **a** (directory after `sdk/src/` is `payments`), **b** (starts with `sdk/tests/`), or **c/d/e** (contains `generated`, `v2`, or `models` at any depth), then the **default label** applies. In this case, the submitted label `@example/sdk-tooling` was incorrect, so the **default must map to a different label** (e.g., `@example/core` or `@example/quality`).  

**Unresolved Alternatives:**  
- The exact default label (e.g., `@example/core` vs. `@example/quality`) is not determined by this example alone.  
- Future cases should prioritize checking conditions **a**, **b**, and **c/d/e** first, and use the default only if all fail.  

**Instance-Specific Guidance:**  
- Avoid assuming `@example/sdk-tooling` is the default.  
- Verify if the path’s structure (e.g., `orders`, `v1`) aligns with other teams’ ownership rules (e.g., `@example/core` for SDK infrastructure).
</trajectory_skill>