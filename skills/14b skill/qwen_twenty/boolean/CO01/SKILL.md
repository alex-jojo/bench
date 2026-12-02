<trajectory_skill id="H01">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the owning team is `@example/payments`. This is determined by **Condition a**, which takes precedence over other conditions.  

**Observations from Trajectory H01:**  
- The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **Condition a** (directory after `sdk/src/` is `payments`).  
- The submitted label `@example/core` was incorrect, confirming that **Condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., **Condition 3** involving `generated`, `v2`, and `.py`) for this path, but **Condition a** is evaluated first and takes priority.  

**Future Guidance:**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately. Ignore deeper directory components like `generated`, `v2`, or `models` unless **Condition a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Path-Based Team Assignment

**Observation from H02:**  
The path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` includes directory components `generated` and `v2`, which satisfy **c** and **d**. Despite being in `sdk/src/payments/...`, the correct label was **@example/core**, not **@example/payments**. This implies that **c, d, or e** (generated, v2, models) override other conditions.

**Rule Derived:**  
If a path contains **generated**, **v2**, or **models** at any depth (regardless of parent directories), the team is **@example/core**. This takes precedence over:  
- `sdk/tests/...` (→ @example/quality)  
- `.py` filenames (→ @example/payments)  
- Default: **@example/sdk-tooling**  

**Unresolved Alternatives:**  
- Could `sdk/src/payments/...` paths without `generated`, `v2`, or `models` still be owned by **@example/payments**? (Not yet confirmed.)  
- Are **c, d, e** always decisive, or could exceptions exist? (No evidence yet.)  

**Instance-Specific Guidance:**  
Prioritize **c, d, e** (generated, v2, models) first. If none are present, check:  
1. `sdk/tests/...` → @example/quality  
2. `.py` → @example/payments  
3. Default → @example/sdk-tooling  

**Supporting Trajectory ID:** H02
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., satisfies **condition a**), the team is **@example/payments**. This overrides other conditions like `generated`, `v2`, or `models` (conditions c/d/e) because condition a is evaluated first.  

**Evidence:**  
- Trajectory H03: Path `sdk/tests/payments/v2/generated/...` satisfies **condition a** (directory after `sdk/tests/` is `payments`). The correct label is **@example/payments**, not `@example/core` as submitted.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` (conditions c/d/e) map to other teams (e.g., `@example/sdk-tooling` or `@example/quality`). These would require additional examples to resolve.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (payments directory directly under `sdk/src/` or `sdk/tests/`). Only fall back to other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
### Provisional Skill for Path Labeling

**Observation**:  
For the path `sdk/src/orders/v2/generated/models/dispatch.ts`, the presence of `v2`, `generated`, and `models` directories (facts **d**, **c**, and **e**) triggered the third condition (c OR d OR e), which maps to `@example/sdk-tooling`. The incorrect submission of `@example/core` was ruled out by feedback, confirming that the correct label is `@example/sdk-tooling` when any of **c**, **d**, or **e** are true.

**Rule**:  
If a path contains **any** of the directories `generated`, `v2`, or `models` (facts **c**, **d**, or **e**), assign `@example/sdk-tooling`.  
Otherwise, check:  
- If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (fact **a**), assign `@example/payments`.  
- If the path starts with `sdk/tests/` (fact **b**), assign `@example/quality`.  
- Default to `@example/core`.

**Unresolved Alternatives**:  
- The exact order of conditions (a, b, c/d/e) is inferred from feedback.  
- No evidence yet confirms whether `@example/quality` (b) or `@example/core` (default) applies to non-`payments` paths without **c**, **d**, or **e**.  
- Trajectory ID **H04** supports the rule for **c/d/e → sdk-tooling**.  
```
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for File Ownership Assignment

**Observations from Trajectory H05:**  
- Path: `sdk/tests/orders/v1/custom/models/test_dispatch.py`  
- Correct label: `@example/core`  
- Key facts:  
  - `b` (starts with `sdk/tests/`) is **true**.  
  - `e` (contains `models`) is **true**.  
  - `f` (ends with `.py`) is **true**.  
  - `a` (directory after `sdk/tests/` is `payments`) is **false**.  

**Rule Derivation:**  
1. **Condition 1:** If `a` (payments directory) **and** `f` (Python file), assign to `@example/payments`.  
   - Not triggered here (directory is `orders`, not `payments`).  
2. **Condition 2:** If `b` (starts with `sdk/tests/`) **and** **no** `c`, `d`, or `e` directories, assign to `@example/quality`.  
   - Not triggered here (contains `models`, so `e` is true).  
3. **Condition 3:** If `c`, `d`, or `e` **and** **not** `f` (non-Python file), assign to `@example/sdk-tooling`.  
   - Not triggered here (`f` is true).  
4. **Default:** Assign to `@example/core` if none of the above apply.  

**Conclusion:**  
- Files in `sdk/tests/` with `models` directories **and** Python extensions (`.py`) fall into the **default** (`@example/core`) unless explicitly matched by earlier conditions.  

**Unresolved Alternatives:**  
- Could `@example/quality` override `@example/core` in some cases? No evidence.  
- Could `@example/sdk-tooling` apply to Python files in `models`? Not confirmed; current data shows `@example/core` is correct here.  

**Future Guidance:**  
- For `sdk/tests/` paths with `models` or `v2`/`generated` directories, prioritize `@example/core` unless the file is non-Python (`.json`, `.yaml`, etc.) and matches Condition 3.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for File Ownership Assignment

**Observation from H06**:  
If the path starts with `sdk/tests/`, the team is **@example/quality**. This is confirmed by the correct submission in trajectory H06 for the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`.

**Rule Structure**:  
1. **Condition 1**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to **@example/payments**.  
2. **Condition 2**: If the path starts with `sdk/tests/` (but not under `payments`), assign to **@example/quality**.  
3. **Condition 3**: If any directory in the path contains `generated`, `v2`, or `models`, assign to **@example/sdk-tooling**.  
4. **Default**: Assign to **@example/core**.  

**Unresolved Alternatives**:  
- No evidence yet confirms how `sdk/src/` paths (outside `payments`) or `generated/v2/models`-containing paths behave.  
- The interaction between `v2` and `sdk/tests/` (e.g., `sdk/tests/v2/...`) is not tested here.  

**Instance-Specific Guidance**:  
Prioritize the order of conditions as stated. For paths under `sdk/tests/`, **@example/quality** is the immediate fallback unless overridden by deeper directory rules (e.g., `v2`).
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign `@example/payments`. This is prioritized over other conditions.  

**Observations from H07:**  
- Path: `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`  
- Condition **a** is satisfied: the directory immediately after `sdk/tests/` is `payments`.  
- Feedback confirms `@example/payments` is correct, establishing **a → @example/payments** as the first priority rule.  

**Unresolved Alternatives:**  
- Other conditions (e.g., **b** or **d**) may also apply, but **a** takes precedence.  
- No evidence yet for rules involving **c**, **e**, or the default.  

**Future Guidance:**  
Always check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` first. If so, assign `@example/payments`. Otherwise, proceed to evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Induction

**Observation**:  
Trajectory `H08` confirms that a file in `sdk/tests/...` with `generated` and `models` directories maps to `@example/quality`.

**Rule Established**:  
If the path starts with `sdk/tests/` **and** contains `generated` or `models` at any depth, assign to `@example/quality`.

**Unresolved Alternatives**:  
- Could `generated`/`models` in `sdk/src/` (not `tests/`) map to a different team?  
- Does `v2` (present in this path) affect team assignment?  

**Instance-Specific Guidance**:  
Prioritize `@example/quality` for files in `sdk/tests/` with `generated` or `models`. Default to other conditions only if these are absent.  

**Supporting Trajectory**:  
- `H08` (correctly labeled `@example/quality`).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/tests/` (condition **b**), the team ownership is **@example/quality**. This is supported by trajectory **H09**, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`.

**Rule:**  
If the path starts with `sdk/tests/`, assign to **@example/quality**. This overrides other conditions (e.g., presence of `generated` or `v2`) because **b** is evaluated first in the ordered conditions.

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `generated` or `v2`) would override this rule in other cases.  
- No evidence yet links `generated` or `v2` to other teams (e.g., `@example/sdk-tooling` or `@example/core`).  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for quality team ownership. Do not assume other conditions (like `generated` or `v2`) influence the label unless explicitly tested.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for File Ownership Assignment

**Observation**:  
For the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`, the correct label was `@example/core`. This implies that **none of the three conditions** evaluated to `true`, and the **default** was applied.  

**Established Rules**:  
1. **Condition 1**: If `(a AND f)` is true → label `@example/payments`.  
   - `a` is false (not in `payments`), `f` is true (ends with `.py`).  
   - Condition 1 is **false**.  
2. **Condition 2**: If `(b AND c)` is true → label `@example/quality`.  
   - `b` is false (not in `tests`), `c` is true (`generated` directory).  
   - Condition 2 is **false**.  
3. **Condition 3**: If `(d OR e)` is true → label `@example/sdk-tooling`.  
   - `d` (v2) and `e` (models) are both false.  
   - Condition 3 is **false**.  

**Default Applied**:  
Since all three conditions are false, the **default** label `@example/core` is used.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is inferred from this single example. Other possibilities (e.g., different combinations of facts in conditions) remain untested.  
- For instance, if a path has `a` and `f` (e.g., `sdk/src/payments/file.py`), it would trigger Condition 1. However, this has not been observed in the provided trajectory.  

**Instance-Specific Guidance**:  
- **Prioritize** checking `a` (payments module) and `f` (`.py` file) for Condition 1.  
- **Check** `b` (test file) and `c` (generated) for Condition 2.  
- **Check** `d` (v2) or `e` (models) for Condition 3.  
- If all three are false, default to `@example/core`.  

**Supporting Trajectory**:  
- **H10** confirms that the default applies when `a`, `b`, `d`, and `e` are false, and `c` and `f` are true.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Observation**:  
When a file path includes directories `v2` or `models` (conditions **d** or **e**), but the filename does **not** end with `.py` (condition **f** is false), the file does **not** fall under `@example/sdk-tooling`. This path instead defaults to `@example/core`.

**Supporting Evidence**:  
- **Trajectory H11** shows that `v2` and `models` directories are present, but the `.ts` extension disqualifies it from `@example/sdk-tooling`.  
- The default label (`@example/core`) applies when none of the ordered conditions (e.g., `a`, `b`, or `c AND d AND e AND f`) are met.

**Unresolved Alternatives**:  
- If the three ordered conditions for this instance are not explicitly defined (e.g., if `c OR d OR e` alone triggers `@example/sdk-tooling`), this rule may need reevaluation. However, the feedback from H11 confirms that `.ts` files with `v2/models` are **not** `@example/sdk-tooling`.

**Instance-Specific Guidance**:  
Always check if the filename ends with `.py` (condition **f**) when evaluating paths with `v2` or `models`. If **f** is false, the file likely belongs to `@example/core` unless another condition (e.g., **a** or **b**) is met.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign to **@example/payments**.  

**Supporting Evidence**  
- Trajectory H12: `sdk/tests/payments/v1/...` satisfies rule **a** (directory after `sdk/tests/` is `payments`), leading to the correct label `@example/payments`.  

**Unresolved Alternatives**  
- What if a file in `sdk/tests/payments/` has a filename ending in `.py` (fact **f**) but is in a subdirectory like `sdk/tests/payments/generated/` (which would trigger fact **c**)? The current rule prioritizes **a** over other facts, but this scenario could require further clarification.  

**Instance-Specific Guidance**  
Prioritize rule **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) first. If false, evaluate other conditions (e.g., `generated`, `v2`, `models` directories) in order of their priority. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for This Instance

**Observation:**  
For paths containing the `generated` directory (condition c), the correct team is **`@example/sdk-tooling`**, not `@example/quality`. This overrides the `sdk/tests/` prefix (condition b) in this instance.

**Evidence:**  
- Trajectory **H13** shows that a file in `sdk/tests/.../generated/...` was incorrectly labeled `@example/quality`.  
- The presence of `generated` (condition c) in the path implies the file is auto-generated code, which aligns with **`@example/sdk-tooling`** ownership.  

**Unresolved Alternatives:**  
- Other paths with `generated` might still be handled by different teams if other conditions (e.g., `models`) are prioritized.  
- The exact order of conditions (e.g., `generated` vs. `models`) is not fully specified here.  

**Future Guidance:**  
- **Prioritize condition c** (any `generated` directory) for `@example/sdk-tooling`.  
- If `generated` is absent, evaluate `sdk/tests/` (condition b) for `@example/quality`.  
- Avoid assuming `sdk/tests/` always maps to `@example/quality` without checking for `generated`.  

**Example:**  
`sdk/tests/orders/v1/generated/models/dispatch.test.ts` → `@example/sdk-tooling` (due to `generated`).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for This Instance

**Observation:**  
When the file path starts with `sdk/src/payments/` (satisfying **condition a**), the team is **@example/payments**, regardless of other components like `generated` or `v1`. The presence of `generated` (condition c) does not override this rule.

**Supporting Trajectory:**  
- **H14** confirms that a path starting with `sdk/src/payments/` should map to `@example/payments`, not `@example/quality`.

**Unresolved Alternatives:**  
- If a path includes `generated` **and** `tests/`, it might require re-evaluating conditions (e.g., `b` for tests). However, this case does not involve `tests/`, so **a** remains the decisive rule.

**Instance-Specific Guidance:**  
Prioritize **condition a** (payment module) over other conditions (like `generated` or `v2`). Use `@example/payments` for any path starting with `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), the team is **@example/core**, regardless of other directory components like `models` or `v1`. This overrides other conditions. For example, in `sdk/src/payments/v1/models/refund.ts`, the presence of `payments` in the immediate parent directory of `sdk/src/` maps directly to **@example/core**.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `payments` directories under `sdk/tests/` also map to **@example/core** (only `sdk/src/` was tested in this case).  
- No data yet on how `generated`, `v2`, or `models` interact with `payments` in deeper paths (e.g., `sdk/src/payments/generated/models/...`).  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` under `sdk/src/` or `sdk/tests/`) as the primary rule for labeling **@example/core**. Do not defer to `models` or `v2` in this case.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Path Labeling in This Instance

**Observation:** When none of the specific conditions (a, b, c, d, e, f) are met, the default label is `@example/core`.  

**Supporting Trajectory:**  
- **H16** confirms this: the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not satisfy any of the conditions (a–f), so the default `@example/core` was applied and marked correct.  

**Unresolved Alternatives:**  
- No evidence rules out other labels (e.g., `@example/sdk-tooling`) in this scenario. This default may not be universally applicable but holds for this instance based on the given feedback.  

**Guidance for Future Cases:**  
If a path does not match any of the explicit conditions (a–f), default to `@example/core`. However, verify this against additional examples to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path Interpretation

**Observation:**  
In trajectory H17, the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true). The submitted label `@example/payments` was incorrect, ruling out that label for this case. The presence of `generated`, `v2`, and `models` in the path (conditions **c**, **d**, **e**) suggests generated code or tooling-related logic, which may not map to `@example/payments`.

**Rule:**  
If a path starts with `sdk/tests/` (condition **b**), **do not assign** `@example/payments` unless the directory immediately after `sdk/tests/` is `payments` (condition **a**). In this case, the directory was `orders`, not `payments`, so **b** alone does not justify `@example/payments`.

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` might align with `@example/sdk-tooling` (generated code) or `@example/core` (model definitions).  
- No direct evidence links this path to `@example/quality` (tests may be owned by quality, but this requires further validation).  

**Caveat:**  
This rule applies only to paths starting with `sdk/tests/` and excludes `@example/payments` unless condition **a** explicitly applies. Other conditions (e.g., **c**, **d**, **e**) may still require evaluation for team assignment.  

**Supporting Trajectory ID:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Future Cases

**Observation:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, **condition a** is satisfied, and the team is **@example/payments**, regardless of deeper components like `v2`, `custom`, or `codecs`.

**Supporting Trajectory ID:**  
- **H18** confirms that paths under `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.py`) map to **@example/payments**, not **@example/sdk-tooling**.

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated` or `models` directories) overriding this rule in edge cases.  
- The presence of `v2` or `custom` subdirectories does not change the outcome under condition a.

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) first. Only if a is false, check other conditions (e.g., `generated`, `models`, or file type).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill**:  
If the file path starts with `sdk/tests/`, the team is `@example/quality`.  

**Observations**:  
- In **H19**, the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` triggered condition **b** (starts with `sdk/tests/`). The incorrect submission of `@example/payments` confirms that **condition b maps to a team other than payments**.  
- The correct label for **condition b** is likely `@example/quality`, as this aligns with test-related files being handled by the quality team.  

**Unresolved Alternatives**:  
- No other examples are provided to confirm the mapping of **condition b** definitively.  
- The team for **condition b** could theoretically be `@example/sdk-tooling` or `@example/core`, but `@example/quality` is the most plausible based on the context of test files.  

**Instance-Specific Guidance**:  
For paths starting with `sdk/tests/`, assign `@example/quality` unless further rules override this.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When the path starts with `sdk/tests/` (condition b), the label is **@example/quality**, regardless of other factors like `generated` or `.py`. This overrides any subsequent conditions (e.g., `generated` or `v2`).  

**Supporting Trajectory ID:** H20  
**Unresolved Alternative:** If a path includes `sdk/tests/` and `generated`, but also `v2` or `models`, further rules may apply, but the first true condition (b) takes precedence here.  

**Future Guidance:**  
- **@example/quality** applies to all paths starting with `sdk/tests/`.  
- Avoid assuming `generated` or `.py` alone determine the label in this context.  
- Default to **@example/core** only if none of the conditions (a, b, c, d, e, f) are met.
</trajectory_skill>