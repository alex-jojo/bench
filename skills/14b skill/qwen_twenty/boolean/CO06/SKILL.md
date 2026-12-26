<trajectory_skill id="H01">


### Skill: Path Ownership for SDK Payments Module

**Observation:**  
When a file path starts with `sdk/src/payments/` (i.e., satisfies condition **a**), the team ownership is **@example/payments**, regardless of deeper directory components like `v2` or `generated`.

**Evidence:**  
- Trajectory H01: The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`). The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** maps to `@example/payments`.

**Unresolved Alternatives:**  
- Other conditions (e.g., **c**, **d**, **f**) may apply to different teams in other contexts, but **a** takes precedence here. No evidence yet links **c**, **d**, or **f** to `@example/sdk-tooling` or other labels in this instance.

**Guidance:**  
Prioritize condition **a** when evaluating paths under `sdk/src/` or `sdk/tests/`. Only consider deeper conditions (e.g., **c**, **d**, **e**) if **a** is false.
</trajectory_skill>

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

<trajectory_skill id="H03">


**Skill:**  
When a file path contains `generated`, `v2`, and `models` directories **and** ends with `.py`, the owning team is **@example/sdk-tooling**. This is supported by trajectory H03, where the incorrect submission of `@example/quality` was ruled out, confirming that such paths fall under SDK tooling rather than quality or core. Unresolved alternatives include whether `@example/core` might apply to `.py` files in non-generated contexts, but the presence of `generated` and `models` here strongly indicates tooling responsibility.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill:**

If a path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` at any depth, assign it to `@example/sdk-tooling`. Otherwise, if it starts with `sdk/tests/` but lacks these components, default to `@example/core` unless another condition applies. This is supported by trajectory H04, where the path `sdk/tests/orders/v2/generated/...` triggered the `sdk-tooling` label, not `core`.

**Unresolved Alternatives:**  
- Could `generated`/`v2`/`models` in `sdk/src/` also map to `sdk-tooling`?  
- What if `sdk/tests/` paths without these components are assigned to `quality` or `core`?  

**Instance-Specific Guidance:**  
Prioritize `sdk-tooling` for `sdk/tests/` paths containing `generated`, `v2`, or `models`. Default to `core` only if no other condition matches.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill Induction:**  
The observation establishes that paths with `v2` in any directory and `.py` filenames (i.e., `d` and `f` true) are labeled `@example/payments`, even if `a` (immediate `payments` directory) is false. This suggests that the condition for `@example/payments` includes `d AND f`, overriding the earlier assumption that `a` alone determines this label.  

**Unresolved Alternatives:**  
- The example contradicts the initial rule that `a` is the sole determinant for `@example/payments`.  
- Other paths with `v2` and `.py` files might also fall under `@example/payments`, but this requires further validation.  

**Instance-Specific Guidance:**  
For paths with `v2` and `.py` files, prioritize `@example/payments` unless another condition explicitly overrides it. Ensure all six facts (a–f) are accounted for in future condition mappings.  

**Supporting Trajectory ID:** H05
</trajectory_skill>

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

<trajectory_skill id="H07">


**Skill:**  
If the path starts with `sdk/tests/` (condition b), assign `@example/core`. This is confirmed by trajectory H07, where the path `sdk/tests/orders/v1/generated/...` triggered the correct label `@example/core`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `generated`, `v2`, `models` directories) may map to `@example/sdk-tooling`, but this is untested here.  
- The `payments` directory (condition a) maps to `@example/payments`, but this path does not satisfy it.  
- Default `@example/quality` remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize condition b (`sdk/tests/` prefix) for `@example/core`. For other paths, check for `payments` (condition a) or generated/v2/models (c/d/e) in order.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/`, the team is **@example/core**. This is supported by trajectory **H08**, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` correctly mapped to `@example/core` due to the `sdk/tests/` prefix. Other factors like `models` or `.py` in the path do not override this rule.  

**Unresolved Alternatives:**  
- Could `sdk/tests/` paths with `generated` or `v2` directories map to a different team?  
- Does the presence of `models` or `.py` ever override the `sdk/tests/` rule?  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix as the primary indicator for `@example/core`. Treat `generated`, `v2`, or `models` as secondary factors only if explicitly tied to other conditions.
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

<trajectory_skill id="H10">


**Provisional Skill:**  
If a path starts with `sdk/tests/payments` (satisfying **a** and **b**), the owning team is **@example/payments**, regardless of other components like `v2` or `.py` files.  

**Supporting Evidence:**  
- Trajectory H10: The path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` starts with `sdk/tests/payments`, satisfying **a** and **b**. The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** and **b** map to **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `v2` or `.py` (facts **d** and **f**) might influence team assignment in other contexts. However, in this case, **a** and **b** take precedence.  

**Instance-Specific Guidance:**  
Prioritize **a** and **b** over **d**, **e**, or **f** when determining team ownership. Use **@example/payments** for paths starting with `sdk/tests/payments`.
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

<trajectory_skill id="H15">


**Skill:**  
If a file's path contains both `generated` and `models` directories (at any depth), the team is **@example/core**.  

**Supporting Evidence:**  
- Trajectory H15: Path `sdk/tests/orders/v1/generated/models/test_dispatch.py` includes `generated` and `models` directories, and was correctly labeled `@example/core`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `generated` + `v2`, or `models` alone) might also map to `@example/core`, but this is untested.  
- The presence of `sdk/tests/` (condition b) does not override this rule in this case.  

**Instance-Specific Guidance:**  
Prioritize the presence of both `generated` and `models` directories over other conditions when assigning ownership.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Future Cases

If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), the file is owned by **@example/payments**, regardless of deeper directory structure or filename. This is determined by **Condition a** being true. 

**Supporting Trajectory ID:** H16  
**Unresolved Alternatives:** Other conditions (e.g., `generated`, `v2`, or `models` directories) could override this if they appear at any depth, but none were present in this case.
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

<trajectory_skill id="H18">


**Provisional Skill:**  
If a file path contains **`generated`**, **`v2`**, and **`models`** directories at any depth, assign **`@example/core`**. This is supported by trajectory **H18**, where `sdk/src/orders/v2/generated/models/dispatch.ts` triggered this rule.  

**Unresolved Alternatives:**  
- Files with `.py` extensions (condition f) might map to `@example/sdk-tooling`, but this case does not apply here.  
- The default `@example/quality` remains untested unless no conditions match.  

**Instance-Specific Guidance:**  
Prioritize the presence of `generated`, `v2`, and `models` directories (in any order or depth) over other conditions. Only if these are absent, evaluate `a`/`b` (payments-related paths) or `f` (`.py` files).
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill

If a file path starts with `sdk/tests/` and the filename does not end with `.py`, label it `@example/core`. This applies to paths like `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` (trajectory H19). 

**Supporting Trajectory ID:** H19  
**Unresolved Alternatives:** Other paths with `sdk/tests/` and `.py` files may fall under different conditions.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the path contains a directory named `models` and the filename ends with `.py`, assign the label `@example/core`.  

**Observations from H20:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- `models` (directory) and `.py` (filename) are both present.  
- Submission `@example/sdk-tooling` was incorrect, confirming that the presence of `models` and `.py` maps to `@example/core`.  

**Unresolved Alternatives:**  
- The exact conditions for `@example/sdk-tooling` remain ambiguous, as other paths (e.g., `generated/.../file.py`) might trigger it.  
- No evidence yet confirms whether `v2` or `generated` directories override this rule.  

**Instance-Specific Guidance:**  
Prioritize `@example/core` for paths with `models` and `.py` files. Re-evaluate if `v2` or `generated` directories are present.
</trajectory_skill>