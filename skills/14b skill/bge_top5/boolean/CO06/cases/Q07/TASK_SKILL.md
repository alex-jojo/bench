<trajectory_skill id="H02">


**Skill:**  
If a file path contains `generated`, `v2`, and ends with `.py`, assign it to `@example/sdk-tooling`, not `@example/payments`. This overrides the `payments` team rule when the directory after `sdk/src/` is not `payments`.  

**Observations:**  
- Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` satisfies `generated` (c), `v2` (d), and `.py` (f).  
- Condition `a` (directory after `sdk/src/` is `payments`) is false.  
- The correct team is determined by the first true condition, which here is `c AND d AND f`, mapping to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence rules out other combinations of conditions (e.g., `models` and `.py` for `@example/core`).  
- Feedback only confirms that `@example/payments` is incorrect for this case.  

**Cite:** Trajectory H02.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/tests/`, assign to **`@example/quality`**.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to **`@example/payments`**.  
Otherwise, if any directory component is `generated`, `v2`, or `models` and the filename ends with `.py`, assign to **`@example/sdk-tooling`**.  
Default to **`@example/core`**.

**Supporting Trajectory ID:** H11  
**Observation:**  
The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/`, satisfying the first condition. The submitted label `@example/payments` was incorrect, confirming that paths starting with `sdk/tests/` map to `@example/quality` instead of `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet determines whether `sdk/src/payments/...` maps to `@example/payments` or another label.  
- The interaction between `generated`, `v2`, or `models` directories and `.py` files (for `@example/sdk-tooling`) remains untested.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Path Labeling

**Observation from Trajectory H13**:  
The path `sdk/src/payments/v1/custom/models/refund.ts` starts with `sdk/src/payments/`, satisfying **condition a** (directory after `sdk/src/` is `payments`). This maps directly to the label `@example/payments`. The presence of `models` (condition e) and `v1` (not condition d) does not override condition a, as the three conditions are evaluated in order. The submitted label `@example/sdk-tooling` was incorrect, confirming that **condition a takes precedence** over other conditions.

**Rule Established**:  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the label is **always** `@example/payments`, regardless of deeper directory components like `models` or `v1`. Conditions c, d, and e are only evaluated if **none** of the earlier conditions (a, b) are met.

**Unresolved Alternatives**:  
- What if a path satisfies both condition a and a later condition (e.g., `sdk/src/payments/models/file.py`)? The rules state that **only the first true condition** is used, so condition a would still override.  
- The exact order of conditions (a, b, then e/f) must be preserved for consistency.  

**Future Guidance**:  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately. Only consider other conditions (e.g., `models`, `generated`) if **none** of the earlier conditions apply.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases

**Observation:**  
If a file's path contains a directory component of `v2` (d) or `models` (e), the team is `@example/quality`, regardless of whether it falls under `payments` (a). This overrides the `payments` condition (a) when both are true.

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v2/custom/models/refund.py` satisfies **d** (contains `v2`) and **e** (contains `models`). Despite **a** (payments), the correct label was `@example/quality`.

**Unresolved Alternatives:**  
- It is unclear whether **c** (generated) alone would trigger `@example/quality` or if **d** and **e** are sufficient.  
- No evidence confirms whether **b** (sdk/tests/) or **f** (filename ends in `.py`) influence the label.  

**Instance-Specific Guidance:**  
Prioritize **d** or **e** (v2/models) over **a** (payments) when determining the team. Default to `@example/core` if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill:**  
If a file path contains **`generated`**, **`v2`**, and **`models`** directories at any depth, assign **`@example/core`**. This is supported by trajectory **H18**, where `sdk/src/orders/v2/generated/models/dispatch.ts` triggered this rule.  

**Unresolved Alternatives:**  
- Files with `.py` extensions (condition f) might map to `@example/sdk-tooling`, but this case does not apply here.  
- The default `@example/quality` remains untested unless no conditions match.  

**Instance-Specific Guidance:**  
Prioritize the presence of `generated`, `v2`, and `models` directories (in any order or depth) over other conditions. Only if these are absent, evaluate `a`/`b` (payments-related paths) or `f` (`.py` files).
</trajectory_skill>