<trajectory_skill id="H01">


**Skill for Future Cases:**

When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories, or `.py` filenames). 

**Evidence from H01:**  
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.ts`  
- Condition **a** is true (immediately after `sdk/src/` is `payments`).  
- Despite `generated` (c) and `v2` (d) in the path, **a** is evaluated first and determines the label.  

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) **and** **a** is false (e.g., `sdk/tests/non-payments/...`), then **b** would apply.  
- If **a** is false and **c**, **d**, or **e** are true **and** **f** is true (e.g., `sdk/src/non-payments/models/file.py`), then **@example/core** or **@example/sdk-tooling** might apply, but this requires further testing.  

**Instance-Specific Guidance:**  
Always prioritize **a** (payments directory) over other conditions. Only consider **c**, **d**, or **e** if **a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill:**

When a file path starts with `sdk/src/payments/` (satisfying condition **a**) and contains the directory component `v2` (satisfying **d**) while the filename does **not** end with `.py` (¬**f**), assign the label `@example/quality`. This overrides the default team for payments modules when `v2` is present and the file is not a Python script. 

**Supporting Trajectory ID:** H02  
**Unresolved Alternatives:**  
- Could `v2` in `sdk/src/payments/v2/...` be part of a generated or model directory (which would trigger **c** or **e**)?  
- Does `v2` in non-Python files (e.g., `.ts`) always map to `@example/quality`?  

**Instance-Specific Guidance:**  
Prioritize **d AND ¬f** over **a** when determining team ownership for files in `payments/` directories.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
# Provisional Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/` are labeled `@example/quality` (confirmed by H03).  

**Rule**:  
1. If the path starts with `sdk/tests/` → `@example/quality`  
2. Else if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → `@example/payments`  
3. Else if any directory component is `generated`, `v2`, or `models` → `@example/sdk-tooling`  
4. Default → `@example/core`  

**Evidence**:  
- H03 confirms `sdk/tests/...` maps to `@example/quality`  
- Unresolved: How `sdk/src/payments/...` vs `sdk/tests/payments/...` differ in team ownership (both satisfy condition 1 and 2, but order of evaluation may override)  
- Alternative: Could `filename ending with .py` (fact f) influence team, but no feedback exists to confirm.  
```
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), assign it to `@example/payments` immediately, regardless of other conditions like `v2` or `.py` extensions. This overrides lower-priority rules (e.g., `d AND f` for `@example/sdk-tooling`).  

**Evidence:**  
- Trajectory **H04** shows that the path `sdk/src/payments/v2/...` satisfies **a** (immediate `payments` directory after `sdk/src/`), which should map to `@example/payments`. The incorrect submission of `@example/quality` was ruled out, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- If **a** is false, paths with `v2` and `.py` (e.g., `sdk/tests/.../v2/.../file.py`) might map to `@example/sdk-tooling` (via **d AND f**), but this is untested in the provided data.  
- Paths containing `generated` or `models` (conditions **c** or **e**) would require further validation to confirm their mapping to `@example/core`.  

**Instance-Specific Guidance:**  
Prioritize **a** (immediate `payments` directory) over other conditions. Only evaluate `d AND f` or `c OR e` if **a** is false.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill:**  
When a file path starts with `sdk/tests/` and contains a `models` directory component (regardless of depth), the owning team is **@example/sdk-tooling**, not @example/quality. This overrides the default assumption that test files in `sdk/tests/` belong to quality.  

**Evidence:**  
- Trajectory H05: The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` includes `models` (fact e) and starts with `sdk/tests/` (fact b). The submission of @example/quality was incorrect, ruling out that label for this pattern.  
- Alternative: If `models` were absent, the default might apply, but its presence here triggers the `sdk-tooling` rule.  

**Unresolved Alternatives:**  
- Whether other combinations of `generated` (c) or `v2` (d) with `sdk/tests/` also map to `sdk-tooling` remains untested.  
- The role of file extensions (e.g., `.test.ts` vs. `.py`) in determining labels is not yet clarified.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If a file path contains the directory component `generated` (at any depth), assign it to `@example/sdk-tooling`. This overrides other conditions like `sdk/tests/` or `.py` extensions.  

**Observations from H06:**  
- Path includes `generated`, satisfying condition c.  
- Submission of `@example/quality` was incorrect, confirming that `generated` maps to `@example/sdk-tooling` rather than `quality`.  

**Unresolved Alternatives:**  
- No evidence yet rules out `@example/core` for `.ts` files or `@example/payments` for non-`generated` paths.  
- Further examples are needed to confirm if `v2` or `models` directories (conditions d/e) influence team assignments.  

**Instance-Specific Guidance:**  
Prioritize `generated` directories for `@example/sdk-tooling`. Avoid assuming `@example/quality` for `sdk/src/` paths unless explicitly under `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes `v2` or `models` in any directory **and** ends with `.py`, it is assigned to `@example/quality`. This was confirmed by trajectory **H07** (`sdk/src/orders/v2/custom/models/dispatch.py` → `@example/quality`).

**Conditions Tested:**  
- **Condition 1 (a):** The directory immediately after `sdk/src/` is `payments` → **False** (directory is `orders`).  
- **Condition 2 (b):** Path starts with `sdk/tests/` → **False** (starts with `sdk/src/`).  
- **Condition 3:** `(d OR e) AND f` → **True** (`v2` and `models` in path, filename ends with `.py`).  

**Default:**  
If none of the above, assign to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet links `generated` directories or other combinations to specific teams.  
- The role of `@example/sdk-tooling` remains untested in this example.  

**Guidance for Future Cases:**  
1. Check if the path starts with `sdk/tests/` → assign to `@example/sdk-tooling`.  
2. Check if `sdk/src/` is immediately followed by `payments` → assign to `@example/payments`.  
3. If the path contains `v2` or `models` **and** ends with `.py` → assign to `@example/quality`.  
4. Default to `@example/core` otherwise.  

**Caveats:**  
- This rule does not yet account for `generated` directories or files not ending in `.py`.  
- Further feedback is needed to confirm mappings for `@example/sdk-tooling` and `@example/core`.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for File Ownership Assignment

**Observation:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the file is owned by **@example/payments**. This is confirmed by trajectory **H08**, where the path `sdk/src/payments/v1/generated/models/refund.py` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition:** The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
- **Action:** Assign **@example/payments**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths starting with `sdk/tests/` or containing `generated`, `models`, or `.py` files) may map to other teams like `@example/quality` or `@example/sdk-tooling`, but this example does not test them.  
- The default label `@example/core` applies only if none of the conditions are met.  

**Guidance:**  
Prioritize checking for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If unmet, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If a file path includes `generated` or `v2` directories **and** ends with `.py`, it belongs to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Default to `@example/quality` for all other cases.  

**Observation:**  
In trajectory H09, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` meets **c (generated)**, **d (v2)**, and **f (.py)**. The first condition (`c OR d AND f`) is true, so the correct team is `@example/sdk-tooling`, not `@example/payments`. The submission was incorrect because it prioritized `a` (payments directory) over the earlier condition involving `generated`/`v2` and `.py`.  

**Unresolved Alternatives:**  
- Could `e (models)` override other conditions if present? Not tested here.  
- Does `b (sdk/tests/)` ever take precedence? Not applicable in this case.  

**Future Guidance:**  
Prioritize conditions involving `generated`, `v2`, and `.py` before evaluating `a` (payments). Default to `@example/quality` only if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Induction:**

- **Observations from Trajectory H10:**  
  The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies:  
  - `a` (directory immediately after `sdk/tests/` is `payments`).  
  - `b` (path starts with `sdk/tests/`).  
  - `c` (`generated` is a directory component).  
  - `e` (`models` is a directory component).  
  - `f` (filename ends with `.py`).  

  Despite satisfying `a` (which might suggest `@example/payments`), the correct label was `@example/core`. This implies that **`a` alone is not sufficient** to assign `@example/payments` in this context.  

- **Key Insight:**  
  The presence of `generated` and `models` directories (facts `c` and `e`) and the `.py` extension (fact `f`) likely triggered a **higher-priority condition** (e.g., `@example/sdk-tooling` or `@example/quality`), but the correct label was `@example/core`. This suggests that **none of the three ordered conditions were met**, and the default `@example/core` was used.  

- **Unresolved Alternatives:**  
  - It is unclear whether the conditions for `@example/sdk-tooling` or `@example/quality` were structured to override `a` in this case.  
  - The example does not confirm whether `a` is mapped to `@example/payments` or if it is excluded by other conditions.  

**Guidance for Future Cases:**  
If a path satisfies `a` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`) **but** also includes `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly overrides it. This aligns with the observed behavior in H10.  

**Instance-Specific Rule:**  
> For paths in `sdk/tests/payments/` with `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly applies.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
### Provisional Skill for Path-to-Team Assignment

**Observation**: When a file path starts with `sdk/tests/` and contains any directory named `generated`, `v2`, or `models` at any depth, the team is `@example/sdk-tooling`.

**Supporting Evidence**:  
- **Trajectory H11**: Path `sdk/tests/payments/v2/custom/models/test_refund.py` includes `v2` and `models` directories, satisfying the condition. The correct label was `@example/sdk-tooling`.

**Unresolved Alternatives**:  
- The rule does not exclude other possibilities (e.g., paths with `payments` and `.py` files might still fall under `@example/payments` if condition 1 is prioritized). However, in this instance, condition 2 took precedence.

**Instance-Specific Guidance**:  
- Prioritize checking for `sdk/tests/` (condition b) and the presence of `generated`, `v2`, or `models` (conditions c, d, e). If met, assign `@example/sdk-tooling`.  
- If no match, apply other conditions or the default `@example/core`/`@example/quality` as needed.
```
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Path Interpretation**  
If the path contains a `models` directory component (fact e) **and** the filename does not end with `.py` (¬f), assign `@example/quality`. This is supported by observation H12, where `sdk/src/orders/v1/custom/models/dispatch.ts` (e=true, f=false) was correctly labeled `@example/quality`.  

**Unresolved Alternatives**  
- The rule for `models` directories may vary for `.py` files (e.g., `@example/core` for `.py` files in `models`).  
- Other conditions (e.g., `sdk/tests/` paths or `generated`/`v2` directories) remain untested in this instance.  

**Instance-Specific Guidance**  
Prioritize checking for `models` in the path and `.py` in the filename. If both are present, default to `@example/core`; if only `models` is present, use `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for This Instance**  
When a file path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct team is **@example/payments**, not **@example/quality**. This is confirmed by the feedback for trajectory **H13**, where the incorrect submission of `@example/quality` was ruled out.  

**Key Observations**  
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` triggers condition **a** (immediate `payments` directory after `sdk/tests/`).  
- Condition **a** takes precedence over other conditions (e.g., **b**, **c**, **d**, **e**, **f**), so the filename (`test_refund.py`) and deeper directories (e.g., `models`) are irrelevant for this case.  
- **@example/quality** is incorrect here, but alternative mappings (e.g., **@example/sdk-tooling** or **@example/core**) remain untested and unresolved.  

**Future Guidance**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign **@example/payments** unless overridden by a higher-priority condition (not applicable here). Avoid assuming `@example/quality` for test files unless explicitly indicated by other rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Path Ownership for Payments Module

**Observations from H14:**
- The path `sdk/src/payments/v1/generated/models/refund.ts` starts with `sdk/src/payments/`, satisfying **condition a** (directory after `sdk/src/` is `payments`).
- Despite containing `generated` and `models` directories (which would trigger **conditions c** and **e**), **condition a** takes precedence in the evaluation order.
- The correct label is **`@example/payments`**, not `@example/core` or other options.

**Rule:**
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the **`@example/payments`** team owns it, regardless of deeper directories like `generated`, `models`, or `v2`.

**Unresolved Alternatives:**
- No evidence yet confirms whether `v2` or `generated` directories in non-`payments` paths affect ownership.
- Default team assignment remains undefined for paths not matching any condition.

**Instance-Specific Guidance:**
Prioritize **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Later directories like `generated`, `models`, or `v2` do not override this.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory H15, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`. Other conditions (e.g., presence of `v2` or `generated`) are not evaluated here, as the first matching condition (b) determines the label. Unresolved: Whether other paths under `sdk/tests/` might map to different teams, but this case confirms the rule.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill Induction:**  
When a file path contains `generated` or `v2` and ends with `.py`, the label `@example/payments` is assigned, even if the immediate directory after `sdk/src/` is not `payments`. This suggests that the presence of `generated` or `v2` in the path, combined with a `.py` extension, overrides the default team assignment rules for this instance. However, this contradicts the stated condition `a` (which requires `payments` as the immediate directory after `sdk/src/`), indicating a possible exception or misalignment in the rule application. Further data is needed to confirm whether this is a general rule or an isolated case.  

**Supporting Trajectory ID:** H16  
**Unresolved Alternatives:** The correct team for paths with `generated`/`v2` and `.py` extensions may depend on other unobserved factors, such as the file's business purpose or deeper directory structure, which are explicitly ignored in the rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for This Instance

**Observations from Trajectory H17:**
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` contains the directory component `models` (fact **e** is true).
- The path starts with `sdk/tests/` (fact **b** is true).
- The filename ends with `.py` (fact **f** is true).

**Condition Evaluation Order:**
1. **Condition 1:** If a directory component is `models` (**e**), assign `@example/core`.
2. **Condition 2:** If the path starts with `sdk/tests/` (**b**), assign `@example/quality`.
3. **Condition 3:** If the filename ends with `.py` (**f**), assign `@example/sdk-tooling`.

**Conclusion:**
- Fact **e** (models in the path) is true and evaluated first, overriding **b** (sdk/tests/). Thus, the correct label is **`@example/core`**, not `@example/quality`.

**Unresolved Alternatives:**
- The condition order could vary (e.g., **b** might be first in other instances). This example confirms that **e** takes precedence here but does not rule out other possibilities for different paths.

**Instance-Specific Guidance:**
- Prioritize directory components like `models` (fact **e**) over `sdk/tests/` (fact **b**) when determining ownership.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If a file path contains the directory `models` (condition e), the team is `@example/core`, not `@example/sdk-tooling`. This overrides the presence of `.py` (condition f) and other factors.  

**Observations from H18:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- `models` is present (e = true), triggering the third condition.  
- The submitted `@example/sdk-tooling` was incorrect because the presence of `models` maps to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `v2` or `generated`), but `models` is explicitly present.  
- The default `@example/sdk-tooling` only applies if none of the conditions are met.  

**Instance-Specific Guidance:**  
Prioritize directory components (`models`, `v2`, `generated`) over filename extensions (`.py`) when determining ownership.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for File Ownership Assignment

**Observation:**  
If a file's path includes the directory component `generated` (condition c), it is owned by the `@example/sdk-tooling` team. This is supported by trajectory **H19**, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` included `generated` and was correctly labeled `@example/sdk-tooling`.

**Key Inference:**  
The presence of `generated` in the path (at any depth) takes precedence over other conditions (e.g., `sdk/tests/` or `payments` directories) for team assignment. This suggests that files in `generated` directories are explicitly managed by the tooling team, regardless of their location within the SDK structure.

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `v2`, `models`, or `sdk/tests/`) might override `generated` in specific cases.  
- No evidence yet confirms whether `generated` directories outside `sdk/` (e.g., in `core/`) would follow the same rule.  

**Guidance for Future Cases:**  
Prioritize checking for the presence of `generated` in the path first. If found, assign to `@example/sdk-tooling`. Otherwise, evaluate other conditions (e.g., `sdk/tests/` for quality, `payments` for payments) in order. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of other conditions like `generated` or `.py` files. This takes precedence over other potential labels.  

**Observations from H20:**  
- Path starts with `sdk/src/payments` → satisfies condition **a** (module is `payments`).  
- `generated` and `.py` are present but are **not** the first-matching condition.  
- The correct label is **@example/payments**, not **@example/sdk-tooling**.  

**Unresolved Alternatives:**  
- No evidence rules out other labels for paths that *also* meet multiple conditions (e.g., `generated` + `.py`). Further examples would clarify prioritization.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) over other conditions. Use `@example/payments` for such paths.
</trajectory_skill>