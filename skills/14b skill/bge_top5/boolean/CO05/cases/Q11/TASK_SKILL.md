<trajectory_skill id="H04">


### Skill:  
**When a path starts with `sdk/tests/payments/` (satisfying condition a), the owning team is `@example/payments` regardless of deeper directories like `generated` or `models`.**  

**Evidence from trajectory H04**:  
- Path: `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **condition a** (starts with `sdk/tests/payments/`) and **fact f** (ends with `.py`).  
- The incorrect submission `@example/core` was ruled out, confirming that **condition a takes precedence** over other factors like `generated`/`models` directories or test files.  

**Unresolved alternatives**:  
- Could `generated`/`models` directories imply a different team (e.g., `@example/sdk-tooling`)? Not ruled out here, but **condition a is explicitly prioritized** in the task rules.  

**Instance-specific guidance**:  
- Always check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first. If true, assign `@example/payments`.  
- Deeper directories (e.g., `v1`, `generated`, `models`) are irrelevant for this condition.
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

<trajectory_skill id="H09">


**Skill:**  
When a file path starts with `sdk/tests/` and contains both `generated` and `v2` directories (regardless of the immediate subdirectory), the `@example/payments` team is responsible. This applies even if the path does not directly fall under `payments/` (as in H09: `sdk/tests/orders/v2/generated/...`).  

**Supporting Evidence:**  
- **H09** confirms that `@example/payments` is correct for paths in `sdk/tests/.../v2/generated/...` despite not meeting condition `a`.  
- Conditions `b` (starts with `sdk/tests/`) and the presence of `generated`/`v2` (conditions `c` and `d`) likely trigger the `@example/payments` label in this instance.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `generated`/`v2` alone (without `payments/`) universally maps to `@example/payments` or if other factors (e.g., `tests` vs. `src`) influence the mapping.  
- The role of condition `a` (explicit `payments/` directory) remains ambiguous in this case.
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