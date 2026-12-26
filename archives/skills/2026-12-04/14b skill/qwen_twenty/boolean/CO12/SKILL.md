<trajectory_skill id="H01">


### Provisional Skill for Path-to-Team Assignment

**Observation from Trajectory H01:**  
When a file path contains `generated` (condition c) **and** ends with `.py` (condition f), **but does not** trigger the first two conditions (a or b), the default label `@example/core` is assigned. This implies that the third condition does **not** involve `(c OR d OR e) AND f` (which would trigger `@example/sdk-tooling`), but instead may involve **`generated` in combination with non-`.py` files** or other untested logic.

**Key Inference:**  
- **`@example/core`** is the fallback when none of the three conditions are met.  
- The presence of `generated` and `.py` in H01 does **not** trigger a specific team label, suggesting that the third condition may require **additional constraints** (e.g., `generated` **without** `.py` files, or other unobserved patterns).  
- **Unresolved alternative:** The third condition could involve `generated` files with non-Python extensions (e.g., `.json`, `.proto`) or other untested combinations of c, d, e, and f.  

**Instance-Specific Guidance:**  
- If a path includes `generated` **and** ends with `.py`, default to `@example/core` unless other conditions (a or b) apply.  
- Test whether the third condition involves `generated` **without** `.py` files to trigger `@example/sdk-tooling`.  

**Unresolved Ambiguity:**  
The exact logic for the third condition (e.g., `(c OR d OR e) AND NOT f`) remains unconfirmed. Further examples are needed to validate this hypothesis.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Path Labeling

**Observation:**  
When a file path ends with `.py` (condition **f**), and the path does **not** match conditions **a** (payments module) or **b** (tests directory), the team label is **@example/sdk-tooling**. This is supported by trajectory **H02**, where the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` (ending in `.py`) was correctly labeled as `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- Other paths ending in `.py` might map to different teams (e.g., `@example/core` or `@example/quality`) if conditions **a** or **b** are true.  
- No evidence yet links **f** to `@example/core` or other labels, but this remains possible for untested paths.  

**Instance-Specific Guidance:**  
Prioritize **f** (`.py` files) for `@example/sdk-tooling` unless **a** or **b** are true. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill:  
If a file path contains the directory component `generated` (fact **c**), assign it to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence**:  
- Trajectory H03: Path includes `generated`, but was incorrectly labeled `@example/core`.  
- Generated code typically falls under SDK tooling responsibilities (e.g., code generation, templates).  

**Unresolved Alternatives**:  
- No evidence yet links `generated` to `@example/quality` or `@example/payments`.  
- Further examples would clarify if `generated` in `sdk/tests/` (fact **b**) or `v2/models` (facts **d** and **e**) changes the team assignment.  

**Guidance**:  
Prioritize fact **c** (presence of `generated`) over the default `@example/core`. Use `@example/sdk-tooling` unless another condition explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill:**  
If a path contains the directory `v2` or `models` at any depth **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.  

**Supporting Evidence:**  
- Trajectory H04: Path `sdk/src/orders/v2/custom/models/dispatch.py` includes `v2` and `models` directories, and the filename ends with `.py`. Correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `generated` (condition c) or other combinations (e.g., `v2` alone) also trigger `@example/sdk-tooling`? Not ruled out by this example.  
- Default behavior (`@example/core`) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `v2`/`models` + `.py` for `@example/sdk-tooling`. Verify if other combinations (e.g., `generated` + `.py`) map to different teams in future observations.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/payments/` (satisfying **a**) and contains at least one of the directories `generated`, `v2`, or `models` (satisfying **c**, **d**, or **e**), the team is **@example/core**. This overrides other potential mappings (e.g., `@example/quality` or `@example/payments`) and is the default when conditions are unmet.

**Key Rule:**  
- If **a** is true (path is in `sdk/src/payments/` or `sdk/tests/payments/`) **AND** **c**, **d**, or **e** is true (any generated, v2, or models directory present at any depth), assign **@example/core**.  
- Otherwise, apply the fallback logic:  
  - If **b** is true (path starts with `sdk/tests/`) and **a** is false, check for **c**, **d**, or **e**. If present, assign **@example/sdk-tooling**; else, **@example/quality**.  
  - If **a** is true and **c**, **d**, or **e** are false, assign **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet confirms how `@example/sdk-tooling` is prioritized over `@example/quality` when **b** is true.  
- The role of **f** (`.py` files) remains untested in this instance.  

**Supporting Trajectory:**  
- **H05**: Confirmed that `sdk/tests/payments/...` with `generated` and `models` directories maps to **@example/core**.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill

**Observation:**  
In trajectory `H06`, the path `sdk/src/payments/v1/custom/codecs/refund_codec.py` (which satisfies **a** and **f**) was correctly labeled `@example/quality`. This establishes that **a AND f** → `@example/quality`.  

**Unresolved Alternatives:**  
- The rule **a AND f** → `@example/quality` is supported by this example, but no other examples are available to confirm or refute it.  
- Other combinations (e.g., **b** → `@example/quality`, **c OR e** → `@example/sdk-tooling`, **d** → `@example/core`, default → `@example/payments`) remain untested and could still apply.  

**Instance-Specific Guidance:**  
For files in `sdk/src/payments` (a) with `.py` filenames (f), label `@example/quality`. For other paths, evaluate **b**, **c**, **d**, **e**, and default rules as per the structure.  

**Caveat:**  
This rule is provisional and based on a single example. Further data is needed to validate or refine it.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. This is supported by trajectory **H07**, where the path `sdk/tests/payments/...` triggered this rule.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths starting with `sdk/tests/` without `payments`, or files in `generated/`/`v2/`/`models/`) may map to other teams, but no evidence is provided here.  
- The presence of `generated`, `v2`, or `models` in the path does not override this rule, as condition **a** takes precedence.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) over other conditions. If **a** is true, use `@example/payments` regardless of other path components.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
**Skill:**  
When a file path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models` at any depth, assign it to `@example/core`. If none of these apply, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If not, check if the filename ends with `.py` (assign to `@example/sdk-tooling`). Default to `@example/quality` otherwise.

**Evidence:**  
Trajectory H08 confirms that `sdk/tests/payments/v2/generated/models/test_refund.py` (which satisfies `b` and `c`/`d`/`e`) maps to `@example/core`, overriding the `payments` directory rule. This establishes that generated/test infrastructure under `sdk/tests/` is owned by `@example/core`.

**Unresolved Alternatives:**  
It is unclear if `@example/core` also owns files in `sdk/src/` with `generated`, `v2`, or `models`. Further examples would clarify whether this rule applies symmetrically to `sdk/src/` or only `sdk/tests/`.
```
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (condition **b**), assign `@example/sdk-tooling`. If the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign `@example/quality`. Default to `@example/core`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies **a** (starts with `sdk/tests/payments/`), so **a** is true.  
- The incorrect submission `@example/sdk-tooling` implies **b** was mistakenly prioritized over **a**.  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) suggests **@example/quality** might be a fallback, but **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence confirms the exact mapping of **b** or **c/d/e** to labels.  
- The default (`@example/core`) remains untested.  

**Instance-Specific Guidance:**  
Prioritize **a** > **b** > **c/d/e**. Use **@example/payments** for `payments/` subpaths, **@example/sdk-tooling** for `sdk/tests/` paths not under `payments`, and **@example/quality** for generated/v2/models files.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for this instance:**  
If the file path starts with `sdk/tests/`, the owning team is **@example/sdk-tooling**.  

**Observations from trajectory H10:**  
- Path: `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`  
- Matches condition **b** (starts with `sdk/tests/`).  
- Correct label: `@example/sdk-tooling` confirms this mapping.  

**Unresolved alternatives:**  
- No evidence yet for how other conditions (e.g., `generated`, `v2`, `models`) map to teams.  
- The default team (if none of the conditions apply) remains unspecified.  

**Future guidance:**  
- Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/sdk-tooling`.  
- Test other conditions (e.g., `generated`, `v2`, `models`) in separate examples to complete the mapping.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the path starts with `sdk/tests/` **and** contains a `generated`, `v2`, or `models` directory component, assign to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/` but lacks those components, assign to `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Default to `@example/core`.  

**Observations from H11:**  
- Path starts with `sdk/tests/` (condition 3).  
- Contains `generated` (condition 2).  
- The correct label is `@example/sdk-tooling`, not `@example/quality`.  

**Unresolved Alternatives:**  
- Could `generated` directories always map to `@example/sdk-tooling`?  
- Does `sdk/tests/` with no `generated`/`v2`/`models` map to `@example/quality`?  

**Supporting Trajectory ID:** H11.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), the owning team is **@example/quality**. This is supported by the feedback for trajectory **H12**, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled as `@example/payments`. The correct label must be `@example/quality` since the path satisfies condition **b**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `models` or `v2` directories) might override this rule, but no evidence exists in this case.  
- The default team (`@example/core`) remains untested here.  

**Guidance:**  
For paths starting with `sdk/tests/`, prioritize `@example/quality` unless another condition (e.g., `generated`, `v2`, or `models` in any depth) applies.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill:  
If the path contains a directory component `v2` (condition **d**), the file is **not** owned by `@example/payments`. Instead, it likely belongs to `@example/sdk-tooling` or another team based on the ordered conditions.  

**Evidence**:  
- In **H13**, the path `sdk/src/orders/v2/...` contains `v2`, satisfying **d**. The submitted label `@example/payments` was incorrect, ruling out payments for this case.  
- Condition **a** (directory after `sdk/src/` is `payments`) is false here (it’s `orders`).  
- Condition **b** (starts with `sdk/tests/`) is also false.  

**Unresolved Alternatives**:  
- The exact mapping between conditions and labels (e.g., **d** → `@example/sdk-tooling`) is not explicitly confirmed by this example alone.  
- Other paths with `v2` might map to different teams depending on other conditions.  

**Instance-Specific Guidance**:  
For paths with `v2` in any directory, prioritize **d** over **a** or **b**, and avoid labeling as `@example/payments` unless **a** is explicitly satisfied.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases

**Observation:**  
When a file path includes `v2` (condition **d**) **and** is under `sdk/src/` (not `sdk/tests/`), the team is **not** `@example/payments` but likely `@example/sdk-tooling`. This overrides the default assumption from condition **a** (payment module).

**Supporting Trajectory:**  
- **H14** shows that even though the path starts with `sdk/src/payments/` (satisfying **a**), the presence of `v2` (satisfying **d**) invalidates the `@example/payments` label. The correct team must be determined by a higher-priority condition involving **d**.

**Unresolved Alternatives:**  
- It is unclear whether `v2` alone is sufficient to trigger `@example/sdk-tooling` or if additional conditions (e.g., file type `.ts`, nested directories like `codecs`) are required.  
- No evidence yet confirms if `v2` in `sdk/tests/` would map to a different team.

**Instance-Specific Guidance:**  
- **Prioritize condition d** (presence of `v2`) over **a** (payment module) when evaluating paths under `sdk/src/`.  
- If `v2` is present, default to `@example/sdk-tooling` unless another condition explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If a file path starts with `sdk/src/payments/` **and** contains a directory named `v2` or `models` at any depth (conditions `a` AND (`d` OR `e`)), or starts with `sdk/tests/` (condition `b`), assign it to **@example/quality**. Otherwise, if the path contains a `generated` directory (condition `c`), assign to **@example/sdk-tooling**. If the filename ends with `.py` (condition `f`), assign to **@example/core**. Default to **@example/payments** for all other cases.  

**Evidence:**  
- Trajectory H15: Path `sdk/src/payments/v2/custom/models/refund.ts` satisfies `a` (payments module) and `d`/`e` (v2/models), triggering the **@example/quality** rule.  
- Unresolved: Whether `v2`/`models` alone (without `a`) would still map to quality, or if `a` is required. No other trajectories test this.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of other directory components (e.g., `models`, `v1`, etc.).**

**Evidence from trajectory H16:**  
- Path: `sdk/src/payments/v1/custom/models/refund.ts`  
- Condition **a** is satisfied (directory after `sdk/src/` is `payments`).  
- Condition **b** (starts with `sdk/tests/`) is false.  
- Conditions **c**, **d**, **e** (generated, v2, models) are **not** the first true condition.  
- The correct label is `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved alternatives:**  
- No evidence rules out `@example/core` as a default, but condition **a** takes precedence.  
- Paths with `models` or `v2` may trigger other conditions if **a** is false.  

**Future guidance:**  
- Always prioritize **a** (payments module) over other directory components.  
- Only consider `generated`, `v2`, or `models` if **a** is false.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill:  
**When a file path includes the `models` directory component (condition e), the team ownership is determined by this condition rather than the immediate `payments` directory (condition a).**  

**Observation from H17:**  
- The path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies **condition a** (immediate `payments` under `sdk/tests/`) and **condition e** (`models` in the path).  
- The submission `@example/payments` was incorrect, indicating that **condition e** takes precedence over **condition a** in this instance.  

**Unresolved Alternatives:**  
- It is unclear whether `models` always overrides `payments` or if other conditions (e.g., `generated`, `v2`) might interact differently.  
- The exact team mapping for `models` (e.g., `@example/core` vs. `@example/quality`) remains unspecified in the feedback.  

**Instance-Specific Guidance:**  
- Prioritize **condition e** (presence of `models`) over **condition a** when both are true.  
- Avoid assuming `@example/payments` for paths containing `models`, even if they start with `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  

**Supporting Evidence:**  
- Trajectory **H18** confirms this: the path `sdk/tests/payments/v2/...` satisfies condition **a** (immediate directory after `sdk/tests/` is `payments`), leading to the correct label `@example/payments`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., presence of `v2` or `generated`) override this rule? Not in this case, as condition **a** is evaluated first.  
- No evidence yet rules out `@example/quality` or other labels for paths under `payments/`.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over other factors like `v2` or test files. Use `@example/payments` unless a later condition explicitly contradicts it.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the file path contains any of the directories `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the correct team is **@example/core**, not **@example/sdk-tooling**. This overrides the default assumption that such files belong to tooling.  

**Observations from Trajectory H19:**  
- The path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **c**, **d**, and **e**.  
- The submission of `@example/sdk-tooling` was incorrect, confirming that **c/d/e** map to **@example/core** rather than tooling.  
- **Unresolved:** Whether other combinations of **c**, **d**, **e** (e.g., only `generated`) also map to **@example/core** or if additional conditions refine this rule.  

**Guidance:**  
Prioritize **@example/core** for files under `generated`, `v2`, or `models` directories. Use **@example/sdk-tooling** only when none of these directories are present and the file is explicitly tooling-related (e.g., `.py` files in non-generated paths).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When a file path starts with `sdk/tests/` (condition **b**) and contains a `generated` directory (condition **c**), the correct team is **@example/quality**, not **@example/sdk-tooling**. This is inferred from the incorrect submission in **H20**, where the path `sdk/tests/orders/v1/generated/...` satisfied **b** and **c**, but **@example/sdk-tooling** was ruled out by feedback.  

**Unresolved Alternatives:**  
- Could **@example/core** also apply if `generated` directories are part of infrastructure?  
- No evidence yet to distinguish **@example/quality** vs. **@example/core** for `generated` in tests.  

**Instance-Specific Guidance:**  
- Prioritize **@example/quality** for `sdk/tests/` paths with `generated`.  
- Re-evaluate if `v2` (condition **d**) or `models` (condition **e**) appear in the path.
</trajectory_skill>