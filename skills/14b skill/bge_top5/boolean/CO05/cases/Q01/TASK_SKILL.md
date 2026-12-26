<trajectory_skill id="H01">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Otherwise, if the path contains `generated` or `models` directories, assign to `@example/sdk-tooling`. If the path includes `v2` and ends with `.py`, assign to `@example/core`. Default to `@example/quality`.

**Observations from H01:**  
- Path `sdk/src/payments/v1/generated/models/refund.py` satisfies **a** (starts with `sdk/src/payments`) → should map to `@example/payments`.  
- The submission `@example/sdk-tooling` was incorrect, confirming that **a** takes precedence over **c/e**.  

**Unresolved Alternatives:**  
- Could `generated/models` in deeper directories (e.g., `v1/generated/models`) still trigger **c/e** if **a** is false? Not in this case, as **a** was true.  
- No evidence yet for **d/f** (e.g., `v2/*.py`) or **b** (paths starting with `sdk/tests/`).  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) first. Only evaluate **c/e** (generated/models) if **a** is false.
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