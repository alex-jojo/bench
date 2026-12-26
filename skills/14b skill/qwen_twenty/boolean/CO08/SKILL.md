<trajectory_skill id="H01">


**Provisional Skill:**  
If the file path contains any directory component matching `generated`, `v2`, or `models` (at any depth), assign `@example/core`. Otherwise, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) for `@example/payments`, or if it starts with `sdk/tests/` (condition b) for `@example/quality`. If none apply, default to `@example/sdk-tooling`.  

**Observations:**  
- Trajectory H01 shows that `v2` and `models` in the path (satisfying c and e) map to `@example/core`, not `@example/sdk-tooling`.  
- The submission of `@example/sdk-tooling` was incorrect, confirming that `generated`, `v2`, or `models` prioritize `@example/core`.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether `generated`/`v2`/`models` always map to `@example/core`) remains untested by this example alone.  
- No evidence yet confirms if `@example/quality` applies to `sdk/tests/` paths.  

**Instance-Specific Guidance:**  
Prioritize `@example/core` for files with `generated`, `v2`, or `models` in their path. Use `@example/payments` for `sdk/src/payments/` or `sdk/tests/payments/`, and `@example/quality` for `sdk/tests/` paths. Default to `@example/sdk-tooling` only when no other conditions are met.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the file's path contains the directory `models` (condition **e**), assign it to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory **H02** confirms this rule: the path `sdk/src/orders/v1/custom/models/dispatch.ts` includes `models`, and the correct label was `@example/sdk-tooling`.  
- Conditions **a** (directory `payments`) and **b** (starts with `sdk/tests/`) are false here, so the evaluation falls to condition **e**.  

**Unresolved Alternatives:**  
- Other paths with `models` might map to different labels if additional conditions (e.g., `generated`, `v2`, or `payments`) override this rule.  
- No evidence yet rules out `@example/core` or `@example/quality` for `models`-containing paths.  

**Guidance:**  
Prioritize condition **e** (presence of `models`) when evaluating paths, defaulting to `@example/sdk-tooling` unless a higher-priority condition (e.g., **a** or **b**) applies.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Default to Quality for Payments Module Files Without Specific Indicators

**Observations from H03:**
- Path: `sdk/src/payments/v1/custom/codecs/refund_codec.ts`
- Fact `a` (directory after `sdk/src/` is `payments`) is **true**.
- Fact `f` (filename ends with `.py`) is **false** (filename ends with `.ts`).
- Facts `c` (generated), `d` (v2), and `e` (models) are **false**.
- Submitted label `@example/quality` was **correct**.

**Inference:**
- The three conditions for team assignment likely involve:
  1. `c OR d` → `@example/sdk-tooling`
  2. `e AND f` → `@example/core`
  3. `a AND f` → `@example/payments`
- If none of these are true, the **default** is `@example/quality`.

**Guidance:**
- For files in the `payments` module (`a` is true), **only assign `@example/payments` if the file ends with `.py` (`f` is true)**.
- If `a` is true but `f` is false, and no other conditions (`c`, `d`, `e`) are met, the **default** `@example/quality` applies.
- Unresolved: No evidence yet confirms whether `@example/payments` is ever assigned when `f` is false.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
# Provisional Skill for Path-to-Team Mapping

**Observation**: When the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to `@example/payments`.

**Supporting Trajectory**: H04 (`sdk/tests/payments/v1/...` satisfies **a**).

**Unresolved Alternatives**: 
- No evidence yet for when `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**) override **a**.
- Default team assignment remains undefined for paths not matching **a**, **b**, or other conditions.

**Guidance**: Prioritize **a** when the `payments` directory directly follows `sdk/src/` or `sdk/tests/`. For other paths, further conditions (e.g., `generated` or `models`) may apply but require additional examples to confirm.
```
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If a file path contains the directory component `generated` **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory H05: Path includes `generated` and ends with `.py`, correctly labeled `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `generated` + `.py` files also fall under `@example/core` or `@example/quality`? Not ruled out by this example alone.  
- No evidence yet for conditions involving `v2`, `models`, or `payments` directories.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `.py` for `@example/sdk-tooling`. For other cases, check if `sdk/tests/` (quality), `models` (core), or default to payments.
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill for File Ownership Determination**

When a file is located in the `payments` directory (`sdk/src/payments/` or `sdk/tests/payments/`) **and** contains a `models` directory component **and** ends with `.py`, the file is assigned to the default team `@example/quality`. This is because the presence of both `payments` (condition a) and `models` (condition e) combined with the `.py` extension (condition f) does not satisfy any of the three ordered conditions, triggering the default label. 

**Example:**  
In trajectory H06, the path `sdk/src/payments/v1/custom/models/refund.py` meets conditions a, e, and f. None of the three conditions (e.g., `a AND NOT e`, `b AND (c OR d)`, or `e AND NOT a`) are satisfied, leading to the default `@example/quality`. This establishes that the presence of both `payments` and `models` with a `.py` file falls into the default category.  

**Unresolved Alternatives:**  
Other combinations (e.g., `payments` without `models`, or `models` without `payments`) may still require further validation to determine which conditions map to which labels.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for File Ownership Determination

**Observation from H07**:  
For paths starting with `sdk/tests/` (condition **b**), containing at least one of `generated`, `v2`, or `models` directories (conditions **c**, **d**, or **e**), and ending with `.py` (condition **f**), the correct label is **@example/core**. This combination of facts (**b AND (c OR d OR e) AND f**) takes precedence over other conditions, such as the presence of `payments` in the directory structure (condition **a**).

**Key Inferences**:  
- **Confirmed Rule**: Files matching **b AND (c OR d OR e) AND f** → **@example/core**.  
- **Unresolved Alternatives**: Other conditions (e.g., **a** for `payments`) may still apply in different contexts but are **overridden** by this rule when all conditions are met.  
- **Untested Possibilities**: Paths that do not meet **b**, **c**, **d**, **e**, or **f** might default to **@example/quality** or **@example/sdk-tooling**, but no evidence rules these out here.  

**Instance-Specific Guidance**:  
Prioritize **b AND (c OR d OR e) AND f** for files in `sdk/tests/` with test-related subdirectories and `.py` extensions. If this condition is unmet, evaluate **a** (for `payments`) or default to **@example/quality**.  

**Cited Trajectory**:  
- **H07**: Confirmed **@example/core** for `sdk/tests/payments/v2/generated/models/test_refund.py`.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
When a file path contains both `generated` and `v2` directories under `sdk/src/`, assign to `@example/sdk-tooling`.  

**Observations from H08:**  
- Path includes `generated` (c) and `v2` (d) under `sdk/src/` (not `payments`/`tests`).  
- Filename ends with `.py` (f), but this alone does not determine the team.  
- `@example/quality` was incorrectly applied; the presence of `generated` and `v2` suggests code generation/tooling work, aligning with `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence rules out `@example/core` for non-payments files. Further data needed to confirm if `generated`/`v2` exclusively map to `sdk-tooling`.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `v2` in `sdk/src/` → `@example/sdk-tooling`. Avoid `@example/quality` for non-test files in `sdk/src/`.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If a path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This overrides other conditions (e.g., `generated`, `v2`, `.py` files) because **a** is evaluated first. In **H09**, the path satisfied **a** (`sdk/src/payments/...`), so the correct label is `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could **c** (generated) or **d** (v2) ever override **a**? No, because **a** is evaluated first.  
- What if **a** and **c** both apply? **a** takes precedence.  

**Guidance:**  
Always prioritize **a** (payments directory) over **c**, **d**, or **e**. Use `@example/payments` for paths under `sdk/src/payments` or `sdk/tests/payments`.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When the path starts with `sdk/tests/payments/` (satisfying **a**), the label is **@example/payments**, regardless of other conditions like **b** (path starts with `sdk/tests/`) or **e** (contains `models`). The presence of `tests/` or `models` does not override **a**.  

**Supporting Trajectory ID:** H10  
**Unresolved Alternatives:** If **a** is false but **b** and **e** are true, the label might default to **@example/quality** or **@example/sdk-tooling**, but this case confirms **a** takes precedence.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
**Skill:**  
If the path starts with `sdk/tests/` and contains the directory `generated` at any depth, assign to `@example/payments`.  

**Observations:**  
- Trajectory H11 confirms that paths in `sdk/tests/.../generated/...` are labeled `@example/payments`, even if the immediate directory after `sdk/tests/` is not `payments`.  
- This overrides the initial rule (a) that ties `payments` to the immediate directory after `sdk/src/` or `sdk/tests/`.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `models`, `v2`, or `.py` files) might also influence this assignment.  
- The rule may not generalize to other directories (e.g., `sdk/src/.../generated/...`), which are not tested here.  
```
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When a file path starts with `sdk/tests/payments/`, the team is **@example/payments** (condition *a*). The presence of subdirectories like `generated` or `models` does not override this, as condition *a* takes precedence.  

**Observations from H12:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts` satisfies condition *a* (immediately after `sdk/tests/` is `payments`).  
- Incorrect submission of `@example/quality` was ruled out by feedback.  
- Conditions *c* (generated) and *e* (models) are irrelevant here because condition *a* is true first.  

**Unresolved Alternatives:**  
- No evidence rules out other teams for paths with `payments` and `generated/models` (e.g., could `@example/sdk-tooling` own generated code?). However, the task's structure explicitly prioritizes condition *a* over others.  

**Instance-Specific Guidance:**  
Always prioritize condition *a* (direct `payments` module) over subdirectory indicators like `generated` or `models`. Use `@example/payments` for files under `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Future Cases

**Observation:** When a file path starts with `sdk/tests/payments/`, condition **a** is satisfied, and the team is **@example/payments**, regardless of deeper directories like `v2` or `models`.

**Supporting Trajectory ID:** H13  
**Key Insight:**  
- Condition **a** (path starts with `sdk/tests/payments/`) takes precedence over other conditions (e.g., **d** for `v2`, **e** for `models`).  
- The presence of `v2` or `models` in the path does not override condition **a**.  
- The filename (`.test.ts`) and other directory components (e.g., `custom`) are irrelevant for this determination.  

**Unresolved Alternatives:**  
- No evidence rules out the possibility that **other conditions** (e.g., **b** for `sdk/tests/` alone) could apply in paths **not** starting with `payments`.  
- No evidence confirms whether `v2` or `models` would ever override condition **a** in edge cases.  

**Instance-Specific Guidance:**  
- Prioritize condition **a** (check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`).  
- Avoid assuming `v2`/`models` imply `@example/sdk-tooling` or `@example/quality` without explicit rules.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If the path contains both `v2` and `models` directories (at any depth), assign to `@example/payments`. This is supported by trajectory H14, where `sdk/src/orders/v2/custom/models/dispatch.py` triggered the correct label `@example/payments` due to the presence of `v2` and `models`.  

**Unresolved Alternatives:**  
- Other combinations of `v2`/`models` with different parent directories (e.g., `sdk/src/payments/v2/models/...`) might also map to `payments`, but this has not been tested.  
- The role of `generated` or `filename ending in .py` in other conditions remains unconfirmed.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` and `models` directories in any depth if `a` (immediate `payments` directory) and `b` (starts with `sdk/tests/`) are false.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Future Cases

**Observation:**  
When a path starts with `sdk/tests/` (condition b) and contains either `v2` (d) or `models` (e), assigning `@example/core` is incorrect.  

**Evidence:**  
- In trajectory **H15**, the path `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies:  
  - `b` (starts with `sdk/tests/`)  
  - `d` (`v2` in the path)  
  - `e` (`models` in the path)  
  - `f` (ends with `.py`)  
- The submission of `@example/core` was marked **incorrect**, ruling out this label for paths meeting these criteria.  

**Unresolved Alternatives:**  
- The correct label could be `@example/quality` (default) or `@example/sdk-tooling` (if `generated` and `f` are also true, which they are not here).  
- No other trajectory data is available to distinguish between these options.  

**Instance-Specific Guidance:**  
Avoid `@example/core` for paths starting with `sdk/tests/` that include `v2` or `models`. Prioritize checking for `generated` (c) and `f` to evaluate `@example/sdk-tooling`, or default to `@example/quality` if no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill:  
**If the path starts with `sdk/tests/` (condition b) but does not end in `.py` (condition f), and contains a `models` directory (condition e), the team is `@example/sdk-tooling`.**  

**Evidence from trajectory H16:**  
- Path: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`  
  - Starts with `sdk/tests/` → **condition b is true**, but filename ends in `.test.ts` (not `.py`) → **condition f is false**.  
  - Contains `models` directory → **condition e is true**.  
- Since **condition b is true**, it would normally take precedence. However, the feedback rejects `@example/quality`, implying **condition b does not map to `@example/quality`**.  
- **Condition e** (presence of `models`) likely maps to `@example/sdk-tooling`, overriding condition b when combined with other facts.  

**Unresolved alternative:**  
- If `condition b` alone maps to `@example/quality` in other cases, but the presence of `models` (condition e) changes the mapping, this introduces ambiguity. Further examples are needed to confirm whether `condition e` universally overrides `condition b` or only in specific contexts.  

**Instance-specific guidance:**  
- Prioritize **`condition e` (models)** over `condition b` when evaluating paths with test files not ending in `.py`.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill for Team Assignment**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the file is owned by **@example/payments**.  

**Evidence from Trajectory H17**:  
- Path: `sdk/tests/payments/v2/custom/models/test_refund.py`  
- Condition **a** is satisfied: The directory after `sdk/tests/` is `payments`.  
- This maps directly to `@example/payments`, confirmed by correct feedback.  

**Unresolved Alternatives**:  
- If a file is in `sdk/tests/payments/` but also contains `generated/`, `models/`, or `v2/` in its path, these facts (c, d, e) are not evaluated due to the priority of condition **a**.  
- Files in `sdk/src/` or `sdk/tests/` with non-`payments` directories (e.g., `sdk/tests/core/`) would fall to subsequent conditions or the default.  

**Future Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) first. Only evaluate other facts (e.g., `generated`, `models`, `v2`) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When a file path starts with `sdk/tests/payments/` (satisfying **a**), the owning team is **@example/payments**, regardless of deeper directory components like `v2` or `generated`. The presence of `generated` or `v2` does not override this rule.  

**Observations from H18:**  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- **a** is true (directory after `sdk/tests/` is `payments`).  
- **b** is also true (starts with `sdk/tests/`), but **a** takes precedence in the ordered conditions.  
- The incorrect submission of `@example/core` likely stemmed from misinterpreting `generated`/`v2` as indicators of `sdk-tooling` or `core`, but **a** explicitly dictates `@example/payments`.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether **a** or **b** is evaluated first) is critical but not fully clarified by the task definition. However, **a** is explicitly tied to the module name (`payments`), making it a stronger determinant than **b** or **c/d**.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) to assign `@example/payments`. Ignore deeper directories unless **a** is false.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for File Ownership Determination

**Observation:**  
When a file path starts with `sdk/tests/`, it **unambiguously belongs to** `@example/quality`, regardless of other directory components like `payments`, `v2`, or `generated`. This overrides all other conditions.

**Evidence from Trajectory H19:**  
- Path: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`  
- Feedback: `@example/core` is **incorrect**  
- Conclusion: The `sdk/tests/` prefix triggers **condition b**, assigning the file to `@example/quality`.  

**Unresolved Alternatives:**  
- While `payments`, `v2`, and `generated` might suggest other teams (e.g., `@example/sdk-tooling`), **condition b takes precedence** in the evaluation order.  
- No evidence yet confirms whether `@example/payments` or `@example/sdk-tooling` would apply if `sdk/tests/` were absent.  

**Instance-Specific Guidance:**  
Always prioritize the `sdk/tests/` prefix (condition b) as the **first rule**. Subsequent conditions (e.g., `payments`, `generated`, etc.) are irrelevant if `sdk/tests/` is present.  

**Label Mapping for Future Cases:**  
- `sdk/tests/...` → `@example/quality`  
- `sdk/src/payments/...` → `@example/payments`  
- Paths with `generated`, `v2`, or `models` (but not `sdk/tests/`) → `@example/sdk-tooling`  
- Default → `@example/core`
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill for This Instance**  
If the path contains `generated` or `models` (conditions **c** or **e**), assign to `@example/quality`. Otherwise, if the path starts with `sdk/src/payments/` (condition **a**) **and** ends with `.py` (condition **f**), assign to `@example/payments`. If the path starts with `sdk/tests/` (condition **b**) or contains `v2` (condition **d**), assign to `@example/sdk-tooling`. Default to `@example/core`.  

**Evidence**  
- Trajectory **H20** confirms that paths with `generated` (condition **c**) map to `@example/quality`, even if they also satisfy **a** (e.g., `sdk/src/payments/...`).  
- The presence of **c** or **e** takes precedence over **a** and **f** in this instance.  
- **a** and **f** together (e.g., a `.py` file in `sdk/src/payments/`) would map to `@example/payments`, but **c**/**e** override this.  

**Unresolved Alternatives**  
- It is unclear whether **d** (v2) or **b** (sdk/tests/) would override **a** if they appeared in a path without **c** or **e**.  
- The role of **f** (`.py` files) remains untested in this instance.
</trajectory_skill>