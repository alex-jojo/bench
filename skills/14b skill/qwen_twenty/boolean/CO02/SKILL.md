<trajectory_skill id="H01">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes the directory component `models` (condition **e**), it is assigned to `@example/sdk-tooling`, **regardless of** whether the path starts with `sdk/src/payments/` (condition **a**). This overrides the initial assumption that `payments` directories map to `@example/payments`.

**Supporting Evidence:**  
- **Trajectory H01** shows a file in `sdk/src/payments/v2/custom/models/refund.ts` was incorrectly labeled `@example/payments`. The presence of `models` in the path (condition **e**) indicates the correct label is `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- The rule for `models` (condition **e**) may also apply to files in `sdk/tests/` or other directories.  
- No evidence yet confirms whether `v2` (condition **d**) alone affects team assignment.  

**Instance-Specific Guidance:**  
Prioritize **condition e** (presence of `models` in any directory) over **condition a** (paths starting with `sdk/src/payments/`). If `models` is present, assign to `@example/sdk-tooling`. Otherwise, follow the default or other conditions.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Path Prefix Determines Team Ownership

**Observation**:  
When a file path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments`. This is confirmed by trajectory **H02**, where the path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` was correctly labeled as `@example/payments`.

**Key Rule**:  
- **Condition a** is satisfied if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This takes precedence over other conditions (e.g., `generated`, `v2`, `models`) and determines the team as `@example/payments`.

**Unresolved Alternatives**:  
- If a path includes `generated`, `v2`, or `models` but does not start with `payments` (e.g., `sdk/src/models/...`), other conditions may apply. However, this case is not tested here.  
- The default team (if no conditions match) remains unspecified in this example.  

**Future Guidance**:  
Prioritize checking for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`. If matched, assign to `@example/payments`. Otherwise, evaluate deeper directory components for other conditions.
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill for Path-to-Team Mapping**

**Observation:**  
In trajectory H03, the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was correctly labeled `@example/payments`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Fact c** (`contains "generated"` directory)  

**Rule Induction:**  
When a file is in `sdk/tests/` **and** contains the `generated` directory component (fact c), it maps to `@example/payments`. This overrides other potential mappings (e.g., `quality` or `core`) because the first true condition in the evaluation order determines the label.  

**Unresolved Alternatives:**  
- If a file in `sdk/tests/` lacks `generated` but has `models` (fact e), it may map to `@example/quality` (via condition 2: `e OR d`).  
- Files ending in `.py` (fact f) map to `@example/sdk-tooling` (condition 3).  

**Instance-Specific Guidance:**  
Prioritize checking for `sdk/tests/` **and** `generated` (condition 1) before evaluating `models` or `v2` (condition 2). Default to `@example/core` only if none of the conditions apply.  

**Example:**  
- `sdk/tests/.../generated/...` → `@example/payments`  
- `sdk/tests/.../models/...` → `@example/quality`  
- `sdk/src/payments/...` → `@example/payments` (via condition a)
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for File Ownership Assignment

**Observation**:  
When a file path includes any directory component matching `generated`, `v2`, or `models` (conditions c, d, e), it is assigned to `@example/sdk-tooling`. This overrides other potential team assignments (e.g., `@example/payments` or `@example/quality`).  

**Evidence**:  
- **Trajectory H04**: Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` contains `v2` and `generated`, triggering the `@example/sdk-tooling` label. The incorrect submission of `@example/payments` was ruled out by this rule.  

**Unresolved Alternatives**:  
- The exact order of condition evaluation (e.g., whether `generated`/`v2`/`models` takes precedence over `payments`/`tests`) is not explicitly documented but inferred from feedback.  
- No evidence yet confirms whether `models` alone (without `generated` or `v2`) would trigger `@example/sdk-tooling`.  

**Future Guidance**:  
- Prioritize checking for `generated`, `v2`, or `models` in any directory depth first.  
- If none are present, check if the path starts with `sdk/tests/` (assign `@example/quality`) or has `payments` as the immediate child of `sdk/src/` or `sdk/tests/` (assign `@example/payments`).  
- Default to `@example/core` if none apply.  

**Example**:  
A file in `sdk/src/payments/models/file.py` would trigger `@example/sdk-tooling` (due to `models`), not `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Path-to-Team Mapping**  
If a path contains both `v2` and `models` directory components **and** ends with `.py`, label as `@example/payments`.  

**Evidence from Trajectory H05**:  
- Path: `sdk/src/orders/v2/custom/models/dispatch.py`  
  - Contains `v2` and `models` (satisfies both conditions).  
  - Filename ends with `.py` (matches `f`).  
  - Feedback confirms `@example/payments` as correct.  

**Unresolved Alternatives**:  
- No evidence yet rules out other team labels for paths with `v2`/`models` + `.py`.  
- Need more examples to determine if this pattern is exclusive to `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize paths with `v2` and `models` + `.py` for `@example/payments`.  
- Default to `@example/core` unless other conditions (e.g., `a`, `b`) are explicitly met.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`. Otherwise, check if any directory component is `generated`, `v2`, or `models` (in any depth) — assign to `@example/sdk-tooling` if true. If none, check if the directory immediately after `sdk/src/` is `payments` (ignoring filename and deeper `payments` directories) — assign to `@example/payments` if true. Default to `@example/core` otherwise.  

**Supporting Trajectory:**  
- H06: Confirmed that `sdk/tests/...` maps to `@example/quality`.  

**Unresolved Alternatives:**  
- No evidence yet for conflicts between conditions (e.g., a path matching both `sdk/tests/` and `generated`). Prioritize the first true condition as per rules.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper components like `generated` or `models`. This takes precedence over other conditions.  

**Evidence:**  
- Trajectory H07: Path starts with `sdk/src/payments/` (satisfies **a**), so label should be `@example/payments`. The incorrect submission of `@example/sdk-tooling` ignored this rule.  

**Unresolved Alternatives:**  
- Could `generated/models` imply `@example/sdk-tooling`? No, because **a** is evaluated first and overrides other components.  
- Are there exceptions for `generated`/`models`? Not in this instance; **a** is definitive here.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory under `sdk/src`/`sdk/tests`) over any deeper components. Only use `@example/sdk-tooling` if **a** is false and `generated`/`models` are present in the path.  
```
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If a file path starts with `sdk/tests/`, assign it to `@example/quality`. This overrides other potential conditions like `generated` or `v2` because the first true condition (b) takes precedence.  

**Supporting Trajectory:**  
- **H08** confirms that paths under `sdk/tests/` (even with nested `generated` or `v2` directories) map to `@example/quality`.  

**Unresolved Alternatives:**  
- The exact mapping of other conditions (e.g., `generated` → `@example/sdk-tooling`, `v2` → `@example/core`) remains untested in this case.  
- No evidence yet links `payments`-related paths to `@example/payments` in this instance.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Observations from Trajectory H09:**
- Path: `sdk/src/payments/v2/generated/models/refund.py`
- Submitted label: `@example/core` (incorrect)
- Correct label: `@example/payments` (based on rule **a** and **f**)

**Key Rules Established:**
1. **If the path starts with `sdk/src/payments/` (satisfies **a**) and the filename ends with `.py` (**f**), assign to `@example/payments`.  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments` (correct label).

2. **If any directory component is `generated`, `v2`, or `models` (satisfies **c**, **d**, or **e**), assign to `@example/sdk-tooling`** (only if no higher-priority condition applies).  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` also satisfies **c**, **d**, **e**, but **a** and **f** take precedence.

3. **If the path starts with `sdk/tests/` (**b**), assign to `@example/quality`.**  
   - Example: `sdk/tests/payments/model.py` → `@example/quality`.

4. **Default**: Assign to `@example/core` only if none of the above conditions are met.  
   - Example: `sdk/src/utils/config.py` → `@example/core`.

**Unresolved Alternatives:**  
- No evidence yet confirms whether **c**, **d**, or **e** alone (without **a** or **b**) would override **f**.  
- The exact priority of conditions (e.g., whether **a** and **f** always override **c**/**d**/**e**) requires further testing.  

**Future Guidance:**  
- Prioritize **a** (path under `sdk/src/payments/` or `sdk/tests/payments/`) and **f** (`.py` files) first.  
- Use **c**, **d**, or **e** only if **a**/**b** are false.  
- Avoid defaulting to `@example/core` unless all conditions fail.  

**Cited Trajectory:** H09.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Path Labeling

**Observation:**  
When a file path starts with `sdk/tests/` (condition **b**), the correct team label is **`@example/quality`**, not `@example/core`. This is inferred from the submission `H10` where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled `@example/core` (feedback: `correct: false`). 

**Rule:**  
If a path starts with `sdk/tests/`, assign it to **`@example/quality`**. This overrides other conditions (e.g., filename ending in `.py`, presence of `models`, etc.), as the ordered evaluation prioritizes **b**.

**Unresolved Alternatives:**  
- The exact mapping of conditions (a, b, c, d, e, f) to labels is not fully specified in the task definition.  
- Other paths under `sdk/tests/` might have exceptions (e.g., `sdk/tests/payments/...` could map to `@example/payments` instead).  

**Supporting Trajectory:**  
- `H10`: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality` (not `@example/core`).  

**Future Guidance:**  
For paths starting with `sdk/tests/`, default to `@example/quality` unless a deeper directory (e.g., `payments`) explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
### Provisional Skill for File Ownership Classification

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains any of the directories `generated`, `v2`, or `models` at any depth, label the file as `@example/quality`.  

**Supporting Evidence:**  
- **Trajectory H11** confirms this rule: the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` satisfies both `b` (starts with `sdk/tests/`) and `c` (contains `generated`), triggering the `@example/quality` label.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a` for `payments` modules or `c`/`d`/`e` without `b`) may map to different teams (`@example/payments` or `@example/sdk-tooling`), but these are not yet validated by feedback.  
- The default `@example/core` remains untested in this instance.  

**Future Guidance:**  
Prioritize checking for `b` (test paths) and presence of `generated`, `v2`, or `models` to assign `@example/quality`. For non-test paths, evaluate `a` (payments modules) or other conditions.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`, the correct label is `@example/payments`. This path does **not** satisfy condition `a` (the directory after `sdk/src/` is not `payments`), nor does it start with `sdk/tests/` (condition `b` is false). However, it contains the directory component `v2` (condition `d` is true), and the file is not `.py` (condition `f` is false). Despite this, the label `@example/payments` was confirmed correct.

**Inference:**  
This suggests that **paths containing `v2` in any directory (condition `d`) and not explicitly under `payments` (condition `a` false)** are still mapped to `@example/payments`. This overrides the default fallback logic, implying that **`d` alone is sufficient to assign `@example/payments`** in this instance.

**Unresolved Alternatives:**  
- The presence of `v2` may be a proxy for `payments`-related tooling, but this is not explicitly stated in the rules.  
- Other conditions (e.g., `c` or `e`) are not tested in this case and could override this behavior in other scenarios.  

**Instance-Specific Guidance:**  
- If a path contains `v2` (condition `d` is true), **prioritize `@example/payments`** even if it does not fall under `payments/`.  
- Verify whether `v2` is a reliable indicator for `@example/payments` or if this is an exception.  

**Supporting Trajectory ID:**  
- `H12` (confirmed correct label `@example/payments` for path with `v2` but not under `payments/`).
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` (condition **a**). This overrides other conditions like **f** (`.py` files) or defaults.  

**Observations from Trajectory H13:**  
- The path `sdk/src/payments/v1/custom/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated`, `v2`, or `models` directories) in deeper paths.  
- `@example/core` might apply to files outside `payments` directories, but this case explicitly triggers **a**.  

**Future Guidance:**  
Prioritize **a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`. Only consider other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/tests/` **and** the filename ends with `.py`, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If neither, check for any occurrence of `generated`, `v2`, or `models` in the path (assign to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Supporting Trajectory:**  
- H14: `sdk/tests/payments/v1/.../test_refund_codec.py` → satisfies `sdk/tests/` (b) and `.py` (f) → `@example/quality` confirmed.  

**Unresolved Alternatives:**  
- No evidence yet for when `generated`, `v2`, or `models` occur without `sdk/tests/` or `payments`.  
- No examples of `@example/core` being used.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When a path starts with `sdk/tests/` (condition **b** is true), the correct label is **not** `@example/payments`. Instead, prioritize the label associated with condition **b** (e.g., `@example/quality` for test files). The presence of `v2` or `models` in the path (conditions **d** or **e**) does not override condition **b** unless explicitly specified in the rule mapping.  

**Unresolved Alternatives:**  
- The exact mapping from condition **b** to a label (e.g., `@example/quality` vs. `@example/sdk-tooling`) is not fully specified in the feedback.  
- The user’s submission for **H15** incorrectly assumed condition **a** applied, but **b** takes precedence.  

**Supporting Trajectory ID:** H15 (incorrect submission for `sdk/tests/...`).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If a file path contains the directory component `generated` at any depth, assign it to `@example/sdk-tooling`. This is supported by trajectory H16, where the path included `generated` but was incorrectly labeled as `@example/core`. The presence of `generated` overrides the default and rules out other teams like `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v2` or `models` directories (facts d/e) map to specific teams.  
- The default `@example/core` applies only when none of the three conditions (a, b, c) are met.  

**Instance-Specific Guidance:**  
Prioritize `generated` (fact c) in path evaluation. For paths without `generated`, further conditions (e.g., `payments` in `sdk/src/`) may apply.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Path Analysis for Team Assignment

**Observations from H17:**
- Path: `sdk/src/payments/v2/custom/models/refund.py` satisfies **a** (payments directory), **d** (v2), **e** (models), and **f** (.py).
- Correct label: `@example/core`.

**Rule Derivation:**
1. **Condition 1:** If a path contains **both `v2` (d)** and **`models` (e)** directories → assign to `@example/core`.
   - Example: H17's path meets this condition, overriding the presence of `payments` (a).
2. **Condition 2:** If the path is in `payments` (a) and ends with `.py` (f) → assign to `@example/payments`.
3. **Condition 3:** If the path starts with `sdk/tests/` (b) or includes `generated` (c) → assign to `@example/quality`.
4. **Default:** If none of the above apply → `@example/sdk-tooling`.

**Unresolved Alternatives:**
- The role of **c** (`generated`) is untested in this instance but must appear in one of the conditions (per the task structure).
- The interaction between `payments` (a) and `v2/models` (d/e) remains a priority in the hierarchy.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Future Cases
If the file path starts with `sdk/tests/`, assign it to **@example/quality**. This is supported by trajectory **H18**, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` was correctly labeled as quality. 

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, or `payments` directories might suggest other teams (e.g., tooling or core), but the feedback confirms that `sdk/tests/` takes precedence here.  
- No evidence yet rules out other conditions (e.g., `generated` or `v2`) overriding this rule in different contexts.  

**Instance-Specific Guidance**:  
Prioritize the `sdk/tests/` prefix for quality ownership unless contradicted by explicit feedback.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Path-to-Team Mapping**  
If a file is in a directory containing `models` **and** has a `.py` extension, assign to `@example/sdk-tooling`. Otherwise:  
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
2. If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. Default to `@example/core`.  

**Observations from H19**:  
- Path: `sdk/src/orders/v1/custom/models/dispatch.ts`  
- Contains `models` (satisfies e) but filename ends in `.ts` (fails f).  
- No `payments` directory (fails a), not in `sdk/tests/` (fails b).  
- Thus, condition 3 (e AND f) is unmet, defaulting to `@example/core`.  
- Submission of `@example/sdk-tooling` was incorrect, confirming that `e` alone is insufficient without `f`.  

**Unresolved Alternatives**:  
- Could `e` (models) alone map to `@example/core`?  
- Is `@example/sdk-tooling` reserved for generated code (c) or API versions (d)?  
- Are there exceptions for non-Python files in `models`?  

**Cite**: H19 invalidates the assumption that `e` alone triggers `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
### Provisional Skill

**Observation:**  
When the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), the correct team is `@example/payments`, even if the path starts with `sdk/tests/` (condition **b**) or includes generated/test files (conditions **c**, **e**, **f**). 

**Evidence:**  
- Trajectory H20: Path `sdk/tests/payments/...` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Submission of `@example/sdk-tooling` was marked incorrect, confirming **a** overrides other conditions like **b** or **c**.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether generated/test files (conditions **c**, **e**, **f**) would override **a** in other contexts.  
- No data yet on how `@example/core` or `@example/quality` are prioritized against **a**.  

**Future Guidance:**  
Prioritize **a** (payments directory) over **b** (tests path) or **c**/**e**/**f** (generated/models/test files). Default to `@example/payments` if **a** is true.  
```
</trajectory_skill>