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

<trajectory_skill id="H12">


### Skill Induction

**Observation:**  
In trajectory H12, the file `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` was correctly labeled `@example/payments`. This path satisfies **condition d** (directory component `v2` exists) but **not condition a** (immediate directory after `sdk/src/` is `payments`). The correct label was `@example/payments`, suggesting that **condition d** (presence of `v2`) may map to `@example/payments` in this instance, despite the absence of `payments` as the immediate subdirectory of `sdk/src/`.

**Provisional Skill:**  
> **If a file's path contains the directory component `v2` (condition d), then it is owned by `@example/payments`.**  
>  
> **Note:** This overrides the default behavior implied by condition a (which requires `payments` as the immediate subdirectory of `sdk/src/`). This rule is inferred from the single example provided (H12) and may not generalize to all cases. Alternative explanations (e.g., `v2` being a red herring, or other unobserved conditions) remain unresolved.  

**Unresolved Alternatives:**  
- Could the presence of `v2` in the path be a coincidental correlation with the `@example/payments` label?  
- Might the actual rule involve a combination of `v2` and `sdk/src/` (e.g., `sdk/src/` + `v2` → `@example/payments`)?  
- Are there other unobserved conditions that differentiate this case from others?  

**Instance-Specific Guidance:**  
For future cases, prioritize **condition d** (presence of `v2`) when evaluating labels for paths under `sdk/src/`, unless a stronger rule (e.g., condition a) explicitly applies.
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