<trajectory_skill id="H06">


**Provisional Skill for Instance-Specific Labeling**  
When the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **`@example/payments`**, regardless of deeper directories like `v2`, `generated`, or `models`. This takes precedence over other conditions (e.g., `generated` or `tests` in the path).  

**Evidence from Trajectory H06**:  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- Condition **a** is true: The directory immediately after `sdk/tests/` is `payments`.  
- The submitted label `@example/quality` was incorrect because **a** (not **b** or **c/d/e**) determines the team.  

**Unresolved Alternatives**:  
- If a path starts with `sdk/src/` or `sdk/tests/` but **not** `payments`, other conditions (e.g., `generated`, `v2`, or `models`) might apply.  
- No evidence yet confirms how `sdk/src/` vs. `sdk/tests/` affects team assignment beyond `payments`.  

**Future Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Use `@example/payments` for such paths. Avoid assuming `tests` implies `@example/quality` without checking earlier conditions.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` satisfies condition **a** (directory immediately after `sdk/tests/` is `payments`).  
- The correct label was `@example/payments`, confirming that condition **a** maps to this team.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths involving `generated`, `v2`, or `models` directories) are not tested here but could affect team assignments in other cases.  
- The default label (if none of the conditions apply) remains unspecified in this example.  

**Guidance:**  
Prioritize condition **a** when evaluating paths under `sdk/src/` or `sdk/tests/`. Use the default only if no conditions apply.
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

<trajectory_skill id="H17">


**Skill for Future Cases:**
- When the path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`. 
- The presence of `generated`, `v2`, or `models` in the path (conditions **c**, **d**, **e**) does **not** override condition **a** in this case. 
- Trajectory **H17** confirms that `sdk/tests/payments/...` maps to **@example/payments**, not **@example/core**.

**Unresolved Alternatives:**  
- Could `generated` or `models` directories imply a different team (e.g., **@example/sdk-tooling**)? Not ruled out here, but **a** takes precedence.  
- Further data is needed to confirm if `generated`/`models` in `sdk/tests/` ever maps to a different team.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over deeper directory components when determining team ownership.
</trajectory_skill>