<trajectory_skill id="H01">


### Skill:  
**When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign it to `@example/payments` regardless of other directory components like `v2` or `generated`.**  

**Evidence from H01:**  
- Path: `sdk/src/payments/v2/custom/codecs/refund_codec.ts`  
- Condition **a** is satisfied (directory immediately after `sdk/src/` is `payments`).  
- The presence of `v2` (fact **d**) and `codecs` does **not** override condition **a**.  
- The submitted label `@example/sdk-tooling` was incorrect, confirming that condition **a** takes precedence.  

**Unresolved Alternatives:**  
- If a file path includes `generated` or `models` **and** starts with `sdk/src/payments/`, it may still belong to `@example/payments` (condition **a** overrides).  
- No evidence yet confirms whether `v2` alone would trigger a different team (e.g., `@example/sdk-tooling`).  

**Future Guidance:**  
- Prioritize condition **a** (payment module) when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- Treat `v2`, `generated`, or `models` as contextual but not overriding factors unless explicitly tied to other conditions.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
### Provisional Skill for Path-to-Team Mapping

**Observation**:  
When a file path starts with `sdk/tests/` (condition **b**) and contains either `v2` (condition **d**) or `models` (condition **e**) at any depth, **and** the filename ends with `.py` (condition **f**), the team is `@example/sdk-tooling`. This takes precedence over other conditions like **a** (payment module) or **c** (generated files).

**Evidence**:  
- Trajectory **H02** confirms that `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` maps to `@example/sdk-tooling` because it satisfies **b** (starts with `sdk/tests/`), **d** (`v2`), and **f** (`.py`).

**Unresolved Alternatives**:  
- If a path meets **a** (e.g., `sdk/src/payments/...`) but also **b** and **d/e/f**, the order of conditions determines the outcome. This suggests **b + d/e/f** is prioritized over **a** in the rule set, but this hierarchy is not explicitly defined in the task structure.  
- The role of **c** (generated files) and **e** (models) in other contexts (e.g., `sdk/src/models/...`) remains untested.

**Instance-Specific Guidance**:  
- Prioritize checking **b** (tests) + **d/e** (v2/models) + **f** (.py) first. If true, label as `@example/sdk-tooling`.  
- If not, check **a** (payments) next. If true, label as `@example/payments`.  
- Otherwise, check **c** (generated) + **f** (.py) for `@example/quality`, defaulting to `@example/core`.
```
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/payments/...` triggered this rule.  

**Unresolved Alternatives:**  
- Paths starting with `sdk/tests/` but not under `payments` (e.g., `sdk/tests/other/...`) may require further conditions.  
- Files in `generated/`, `v2/`, or `models/` directories (facts c, d, e) with `.py` filenames (fact f) might map to other teams, but this case does not test those.  

**Instance-Specific Guidance:**  
Prioritize condition `a` (payments directory) over `b` (sdk/tests/ prefix) when both are true. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of deeper directories like `v2` or filenames ending in `.py`. This overrides other conditions (e.g., `v2` in the path) because condition **a** takes precedence.  

**Observations from H04:**  
- Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py`  
- Condition **a** is true (directory after `sdk/src/` is `payments`).  
- Submitted label `@example/sdk-tooling` was incorrect, confirming **a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet links `v2` or `codecs` to `@example/sdk-tooling`.  
- Further examples are needed to confirm if `v2` or other subdirectories ever override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) over `v2` or other subdirectories. Use `@example/payments` for paths starting with `sdk/src/payments` or `sdk/tests/payments`.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
**Skill:** If the path starts with `sdk/tests/`, assign to `@example/quality`.  
**Evidence:** Trajectory H05 confirms this, where `sdk/tests/orders/v2/...` was correctly labeled `@example/quality`.  
**Unresolved:** Other conditions (e.g., presence of `v2`, `generated`, or `.py`) may override this rule in other cases, but no conflicting examples are provided here.  
**Guidance:** Prioritize the `sdk/tests/` prefix for `@example/quality` unless a later condition explicitly overrides it.
```
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Team Assignment Based on File Path

**Observations from H06:**
- Path: `sdk/src/payments/v1/generated/codecs/refund_codec.ts`  
- Contains `generated` (c is true) → Label: `@example/core` (correct).

**Rule Induction:**
1. **If any directory component is `generated`** (c), assign to `@example/core`.  
2. **Else if any directory component is `models`** (e), assign to `@example/sdk-tooling`.  
3. **Else if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`** (a), assign to `@example/payments`.  
4. **Default**: `@example/quality` (e.g., for files in `sdk/src/core/` or unrelated paths).

**Unresolved Alternatives:**
- No evidence yet for `@example/quality` or `@example/sdk-tooling` triggers.  
- `@example/payments` may apply to paths like `sdk/src/payments/...` or `sdk/tests/payments/...` (but not if `generated` or `models` are present).  

**Example:**  
- `sdk/src/payments/v2/models/transaction.py` → `@example/sdk-tooling` (due to `models`).  
- `sdk/tests/payments/...` → `@example/payments` (if no `generated`/`models`).  
- `sdk/src/core/utils.py` → `@example/quality` (default).
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill

**Observation:**  
In trajectory H07, the path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfied **a** (directory after `sdk/tests/` is `payments`) and **d** and **e** (contains `v2` and `models`). Despite this, the label `@example/core` (default) was applied, indicating that the three conditions were not triggered. This suggests that the conditions are structured to **exclude** cases where **a** is true **and** **c/d/e** are present.

**Rule Established:**  
If a path satisfies **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) **and** contains **c**, **d**, or **e** (e.g., `generated`, `v2`, `models`), the default label `@example/core` is used. This aligns with H07, where the path met both **a** and **d/e** but triggered the default.

**Unresolved Alternatives:**  
- It is unclear whether this rule applies universally or only to specific subdirectories (e.g., `v2`/`models` under `payments`).  
- Other paths with **a** and **c/d/e** may still trigger non-default labels, requiring further validation.  

**Instance-Specific Guidance:**  
For paths under `sdk/tests/payments/` that also include `v2` or `models`, default to `@example/core` unless explicitly overridden by other conditions.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directory structure or filename. This is determined by **Condition a** (the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`).  

**Supporting Evidence:**  
- Trajectory H08: Path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies Condition a (immediate `payments` directory after `sdk/tests/`) → Correct label: `@example/payments`.  

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` but the immediate next directory is **not** `payments`, other conditions (e.g., `models`, `v2`, or `generated`) might apply. However, this case remains untested.  

**Instance-Specific Guidance:**  
- **Prioritize Condition a** when the path begins with `sdk/src/` or `sdk/tests/` and the next component is `payments`.  
- **Ignore** deeper directories (e.g., `v1`, `models`, `custom`) and filename extensions unless Condition a is false.  

**Example:**  
- `sdk/src/payments/models/transaction.py` → `@example/payments` (Condition a).  
- `sdk/tests/models/refund.test.ts` → Requires checking other conditions (not covered here).
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/tests/` **and** contains a directory named `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`.  

**Observations from H09:**  
- Path starts with `sdk/tests/` (fact **b** is true).  
- Contains `generated` (fact **c** is true) and `v2` (fact **d** is true).  
- The combination `b AND (c OR d OR e)` triggers the `@example/sdk-tooling` label.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `a` or `f`) in this case.  
- The default `@example/quality` remains untested unless a path fails all conditions.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix with `generated`, `v2`, or `models` directories for `@example/sdk-tooling`. Treat `@example/payments` only if the path strictly follows `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for This Instance

**Observation:**  
For paths starting with `sdk/tests/` (condition **b**), the label `@example/core` is **incorrect**. The correct label must be one of the remaining options: `@example/payments`, `@example/quality`, or `@example/sdk-tooling`.

**Evidence:**  
- The path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` starts with `sdk/tests/` (condition **b** is true).  
- The submission of `@example/core` was marked **incorrect**, ruling out that label for this condition.  

**Unresolved Alternatives:**  
- The correct label could be `@example/quality` (if this is a test file for quality assurance) or `@example/sdk-tooling` (if the file relates to SDK infrastructure).  
- No other conditions (e.g., `a`, `c`, `d`, `e`, or `f`) are triggered for this path, so the default label remains unknown.  

**Guidance for Future Cases:**  
- If a path starts with `sdk/tests/` and does not fall under `payments` (condition **a**), **avoid** using `@example/core` as the label.  
- Consider `@example/quality` or `@example/sdk-tooling` as alternatives, depending on the file’s context (e.g., test framework, utility code).  

**Example:**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`  
- Likely Correct Label: `@example/quality` or `@example/sdk-tooling` (not `@example/core`).  

**Note:** This skill is provisional and requires further validation with additional examples.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Path-based Team Assignment for SDK Files

**Observation**:  
In this case, the file path is `sdk/tests/orders/v1/generated/models/dispatch.test.ts`. The path starts with `sdk/tests/` (Condition **b** is true) and contains the directory `generated` (Condition **c** is true) and `models` (Condition **e** is true). The filename does not end in `.py` (Condition **f** is false).

**Rule Derived**:  
- If the path starts with `sdk/tests/` **and** contains any of the directories `generated`, `v2`, or `models` (i.e., **b AND (c OR d OR e)**), assign to **@example/sdk-tooling**.  
- This overrides the default of **@example/quality** (which might be the fallback for test files without specific markers).  

**Unresolved Alternative**:  
While the current rule favors **@example/sdk-tooling** for test files with generated/model content, it’s unclear whether **@example/quality** would still apply to test files without such markers (e.g., `sdk/tests/orders/v1/order.test.ts`). This requires further validation.  

**Supporting Trajectory**:  
- **H11** confirms that `sdk/tests/.../generated/models/...` maps to **@example/sdk-tooling**, not **@example/quality**.  

**Action for Future Cases**:  
Check for `sdk/tests/` **and** presence of `generated`, `v2`, or `models` in the path. Assign **@example/sdk-tooling** if both are true; otherwise, default to **@example/quality** unless another rule applies.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill

If the file path starts with `sdk/tests/payments` (i.e., satisfies **a** and **b**), assign it to `@example/core`. This is supported by trajectory **H12**, where the path `sdk/tests/payments/v2/generated/models/refund.test.ts` was correctly labeled `@example/core`. 

**Unresolved alternatives**:  
- The presence of `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**) may override this rule in other cases, but no such conflict is observed here.  
- Files in `sdk/src/payments/...` (satisfying **a** but not **b**) might fall under a different team (e.g., `@example/payments`), but this remains untested.  

**Instance-specific guidance**: Prioritize **a AND b** for `@example/core`. If unmet, evaluate **c OR d OR e** for `@example/sdk-tooling`, then **f** for `@example/quality`, defaulting to `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the path starts with `sdk/tests/` and contains a `v2` or `models` directory component, assign to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/` and lacks such components, default to `@example/quality` unless another condition (e.g., `payments` in the immediate directory) applies.  

**Evidence:**  
- Trajectory H13: Path starts with `sdk/tests/` (condition b) and contains `v2` and `models` (conditions d and e). The incorrect submission of `@example/quality` suggests the correct team is `@example/sdk-tooling` when `b` is true **and** `d`/`e` are present.  

**Unresolved Alternatives:**  
- Could `@example/core` apply if the filename ends with `.py` (condition f)? Not confirmed here, as `f` alone does not override the hierarchy.  
- The exact order of conditions (e.g., whether `d`/`e` supersede `b`) remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize `sdk/tooling` for `sdk/tests/` paths with `v2`/`models`. Default to `quality` only if no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directories like `generated` or `models`. These nested components (c, e) do not override condition **a** if **a** is already true.  

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **a** (immediate `payments` directory after `sdk/src/`). Despite containing `generated` (c) and `models` (e), **a** takes precedence. The incorrect submission of `@example/sdk-tooling` was ruled out, confirming **a** maps to **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` alone (without **a** or **b**) would map to another team. Further observations are needed.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the file path contains the directory component `generated`, assign `@example/core`. This is supported by trajectory H15, where the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` included `generated`, and the correct label was `@example/core`. Other possibilities (e.g., `@example/payments` due to `payments` in the path) are ruled out by the priority of conditions, assuming `generated` takes precedence. Unresolved alternatives include whether `v2` or `payments` might override this in other cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Future Cases
**Observation:** When the path starts with `sdk/tests/` (condition b is true), the team is **@example/quality**, even if the path contains `generated` or `v2` directories. 

**Supporting Trajectory:** H16 (path: `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts`) incorrectly labeled as `@example/sdk-tooling`. The correct label is `@example/quality` because the path starts with `sdk/tests/`, which takes precedence over other conditions.

**Unresolved Alternatives:** The presence of `generated` or `v2` might suggest `@example/sdk-tooling`, but the hierarchy of conditions (b > c/d) rules this out here. Further data would clarify if `generated`/`v2` paths under `sdk/tests/` ever map to a different team.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill:**  
If the path contains any of the directories `generated`, `v2`, or `models` **and** the filename ends with `.py`, the label is `@example/core`. Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, label `@example/payments`; if it starts with `sdk/tests/`, label `@example/quality`; otherwise, label `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory H17: Path `sdk/src/orders/v2/custom/models/dispatch.py` contains `v2`, `models`, and ends with `.py` → maps to `@example/core` (not `@example/sdk-tooling`).  
- Unresolved: No evidence yet confirms whether `@example/core` is the only mapping for condition 3, but this aligns with the feedback.  

**Alternative:**  
If the condition `(c OR d OR e) AND f` mapped to `@example/sdk-tooling`, the submission would have been correct. However, the feedback rules out this possibility, suggesting the mapping is `@example/core` instead.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill:  
If the file path contains `generated`, `v2`, or `models` at any depth **and** ends with `.py`, label it `@example/sdk-tooling`. Otherwise, check:  
- If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, label `@example/payments`.  
- If the path starts with `sdk/tests/`, label `@example/quality`.  
- Default to `@example/core`.  

**Example:**  
`sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` contains `generated` and ends with `.py`, so it maps to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `generated`/`v2`/`models` in subdirectories (e.g., `payments/v2/generated/`) override `payments`-based labels? The evidence here supports it, but deeper testing is needed.  
- Are there exceptions where `sdk/tests/` paths with `generated`/`v2`/`models` should fall under `@example/quality` instead? Not confirmed by this example.  

**Trajectory ID:** H18.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
When a file path starts with `sdk/src/` and does not contain `payments` as the immediate subdirectory (violating condition a), and none of the other conditions (b, c, d, e, f) are met, the default label is **not** `@example/core`. This is evidenced by trajectory H19, where `sdk/src/orders/...` triggered the default but `@example/core` was incorrectly submitted. The correct label in such cases must be determined by other untested rules (e.g., `@example/quality` or `@example/sdk-tooling`).  

**Unresolved Alternatives:**  
- The default label could be `@example/quality` or `@example/sdk-tooling`, but this remains unverified.  
- No other trajectories are provided to confirm the mapping of the default to a specific team.  

**Instance-Specific Guidance:**  
Avoid using `@example/core` as the default when paths fall outside the `payments` module and lack other condition triggers. Investigate additional rules or team-specific patterns for such cases.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a file path contains the directory `generated` (condition c), assign it to `@example/sdk-tooling`.  

**Observations from H20:**  
- The path includes `generated` (c = true) and `v2` (d = true), but no `models` (e = false).  
- The filename ends in `.ts` (f = false), and the path starts with `sdk/src/` (b = false).  
- The directory after `sdk/src/` is `orders` (a = false).  
- The correct label is **not** `@example/payments` (ruled out by feedback).  

**Unresolved Alternatives:**  
- While `v2` (d) and `generated` (c) both match, the presence of `generated` takes precedence in this case.  
- No evidence yet links `v2` or `models` to other teams.  

**Future Guidance:**  
Prioritize `generated` (c) for `@example/sdk-tooling`. Avoid assuming `payments` unless `sdk/src/payments/` or `sdk/tests/payments/` is explicitly present.
</trajectory_skill>