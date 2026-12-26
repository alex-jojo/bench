<trajectory_skill id="H01">


### Skill:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), the file is owned by **@example/payments**. This overrides other conditions like `generated` (c), `v2` (d), or `.py` (f).  

**Evidence**:  
- In **H01**, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **a** (starts with `sdk/src/payments`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **@example/payments** is the correct team for **a**.  

**Unresolved alternatives**:  
- The presence of `generated` (c) or `v2` (d) might suggest other teams (e.g., tooling or quality), but **a** takes precedence.  
- No evidence yet links `generated`/`v2` to specific teams.  

**Future guidance**: Prioritize **a** (payments directory) over other facts. Use **@example/payments** unless **a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for File Ownership Determination

**Observation:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**) and contains directory components like `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), but the filename does **not** end with `.py` (condition **f** is false), the file defaults to the `@example/core` team. This occurs because:  
- **Condition 1** (a) is true, but **c/d/e** being true invalidates it (since the rule likely requires **a** and **not** **c/d/e**).  
- **Condition 3** (c/d/e) is true, but **f** is false, so it fails.  
- **Condition 2** (b) is false.  

**Example:**  
Path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggers **a** and **c/d**, but **f** is false. All three conditions fail, so the **default** `@example/core` is applied.  

**Unresolved Alternatives:**  
- If the filename were `.py`, **condition 3** would apply (assuming **c/d/e** and **f** are both true), leading to `@example/sdk-tooling`.  
- If **c/d/e** were absent, **condition 1** would apply, leading to `@example/payments`.  

**Supporting Trajectory ID:** H02.  

**Instance-Specific Guidance:**  
- Prioritize **c/d/e** and **f** when evaluating paths under **a**.  
- Avoid assuming **a** implies `@example/payments` if **c/d/e** is present.
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill for This Instance**  
If the path starts with `sdk/tests/payments/`, assign to `@example/payments`. This overrides other conditions (e.g., `generated`, `v2`, or `sdk/tests/` alone). The presence of `generated` or `v2` in the path does not override this rule. Default to `@example/core` only if none of the conditions apply.  

**Evidence**  
- Trajectory H03: Path `sdk/tests/payments/v2/generated/...` satisfies condition **a** (immediate `payments` directory under `sdk/tests/`), which maps to `@example/payments`. The incorrect submission of `@example/core` confirms that the rule prioritizes **a** over defaults.  

**Unresolved Alternatives**  
- Could condition **b** (path starts with `sdk/tests/`) map to `@example/quality`? Not confirmed here, as **a** takes precedence.  
- Could `generated` or `v2` (facts **c** and **d**) map to `@example/sdk-tooling`? Unlikely in this case, as **a** is true.  

**Guidance**  
Always check for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. Only apply other conditions (e.g., `generated`, `v2`, or `sdk/tests/` alone) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If a file path contains any of `generated`, `v2`, or `models` directories (at any depth), it belongs to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence from H04:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `v2`, `generated`, and `models` (all satisfy c, d, e).  
- Rule a (payments) and b (tests) are false.  
- The first true condition (c/d/e) maps to **@example/sdk-tooling**, not **@example/core**.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `@example/quality` or `@example/payments`) in this case, but the presence of c/d/e takes precedence.  

**Future Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory depth. Use **@example/sdk-tooling** for these cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill
**If the path starts with `sdk/tests/`, the team is `@example/core`.**

**Observations from Trajectory H05**:  
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying condition **b**.  
- No higher-priority condition (e.g., **a** or **c/d/e**) was met, so **b** determined the label.  
- The correct label `@example/core` confirms this rule.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., `generated`, `v2`, `models`) override this rule? Not in this case, but untested.  
- Example: A path like `sdk/tests/generated/models/file.py` might trigger **c** and **e**, but **b** would still take precedence unless the conditions for **c/d/e** are prioritized higher (unconfirmed).  

**Instance-Specific Guidance**:  
- Prioritize **b** (paths starting with `sdk/tests/`) for `@example/core`.  
- Test edge cases where `sdk/tests/` paths also contain `generated`, `models`, or `v2` to confirm **b** remains the dominant condition.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`.  

**Supporting Evidence:**  
- Trajectory H06: Path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`, confirming that paths starting with `sdk/tests/` map to this team.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether paths under `sdk/src/` (but not `payments`) or other directories (e.g., `generated`, `v2`, `models`) map to other teams. Further observations are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix for `@example/quality`. For other paths, evaluate deeper directory components (e.g., `payments`, `generated`, `v2`, `models`) or filename extensions (e.g., `.py`) to determine ownership.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
# Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/payments/` (satisfying condition **a**) map to `@example/payments`, even if they contain other components like `v2` (condition **d**) or `generated` (condition **c**).

**Supporting Trajectory**: H07 confirms this pattern, as the path `sdk/tests/payments/v2/...` was correctly labeled `@example/payments`.

**Unresolved Alternatives**: 
- Could paths under `sdk/src/payments/` also map to `@example/payments`? (Not tested here)
- Does the presence of `models` (condition **e**) or `generated` (condition **c**) ever override condition **a**? (No evidence for this)

**Instance-Specific Guidance**: Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`). Later components like `v2` or `models` do not override this. Use `@example/payments` for any path matching `sdk/(src|tests)/payments/...`.
```
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/` (fact **b**) **and** contains a directory named `generated` (fact **c**) or `models` (fact **e**), assign to **@example/quality**.  

**Supporting Trajectory ID:** H08  
**Unresolved Alternatives:**  
- No other conditions or labels are tested in this example.  
- The presence of `v2` (fact **d**) and `.py` (fact **f**) is not explicitly tied to a label here, so their relevance remains uncertain.  
- The default label (`@example/core`) is not ruled out for paths not matching the above conditions.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a path starts with `sdk/tests/` **and** contains either `generated` or `v2` in any directory component, the team is `@example/quality`.  

**Supporting Evidence:**  
- **Trajectory H09**: Path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfies both `b` (starts with `sdk/tests/`) and `c`/`d` (contains `generated` and `v2`). The correct label was `@example/quality`.  

**Unresolved Alternatives:**  
- The exact conditions for other teams (e.g., `@example/sdk-tooling`, `@example/core`) are not fully determined by this single example.  
- The role of `e` (directory `models`) or `f` (filename ends in `.py`) in other cases remains untested.  

**Instance-Specific Guidance:**  
- Prioritize `b` (tests directory) with `c` or `d` (generated/v2) for `@example/quality`.  
- If no match, evaluate other conditions (e.g., `a` for `@example/payments`) or default to `@example/core`.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Path-based Team Assignment Logic

**Observation:**  
The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` triggered the **default** label `@example/core`. This implies none of the three conditions were met. The path includes `generated` (fact **c**), but it lacks `v2` (fact **d**), so the condition **(c AND d)** (→ quality) is false. The path also lacks `models` (fact **e**) and ends in `.py` (fact **f**), so **(e AND f)** (→ sdk-tooling) is false. The first directory after `sdk/src/` is `orders`, not `payments` (fact **a**), and the path does not start with `sdk/tests/` (fact **b**), so **(a AND b)** (→ payments) is false.

**Provisional Rule:**  
- **Condition 1:** `a AND b` → `@example/payments`  
- **Condition 2:** `c AND d` → `@example/quality`  
- **Condition 3:** `e AND f` → `@example/sdk-tooling`  
- **Default:** `@example/core`  

**Unresolved Alternatives:**  
- The combination of `c` (generated) and `f` (.py) is not sufficient to trigger a condition, suggesting that **both** `c` and `d` (or `e` and `f`) must be true for a team label to override the default.  
- No evidence yet confirms whether `d` (v2) or `e` (models) alone would trigger a condition if paired with other facts.  

**Instance-Specific Guidance:**  
- Prioritize checking for **exact matches** of the three conditions in order. If none apply, assign the default.  
- Avoid assuming that partial matches (e.g., `c` alone) imply a team label unless explicitly required by a condition.  

**Cited Trajectory:**  
- **H10** confirms the default label is used when no conditions are met.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for This Instance

**Rule:**  
If the path contains both `v2` and `models` directories at any depth, assign to `@example/core`. If not, check if the path starts with `sdk/src/payments` or `sdk/tests/payments` (assign to `@example/payments`). If there's a `generated` directory, assign to `@example/quality`. Otherwise, default to `@example/sdk-tooling`.

**Supporting Evidence:**  
- Trajectory `H11` shows the path `sdk/src/orders/v2/custom/models/dispatch.ts` contains `v2` and `models` directories, which would trigger the `@example/core` label. The incorrect submission of `@example/sdk-tooling` confirms this rule.

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `v2` and `models` are checked before `generated` or `payments`) is not fully tested in this trajectory.  
- The role of `filename` (e.g., `.ts` vs. `.py`) in the conditions remains unexplored here.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` and `models` directories first. If they are present, assign to `@example/core`. Otherwise, follow the fallback logic.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
# Skill: Payments Module Ownership

**Observation**: When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), the team is **@example/payments**. This is confirmed by trajectory **H12**, where the path `sdk/tests/payments/v1/...` triggered condition **a** and received correct feedback.

**Rule**:  
If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments`, assign **@example/payments**. This overrides other conditions (e.g., `generated`, `models`, or `.py` files) because **a** is evaluated first.

**Unresolved Alternatives**:  
- Paths in `sdk/src/` or `sdk/tests/` with non-`payments` directories (e.g., `sdk/src/auth/`) require checking subsequent conditions.  
- Files in `generated/`, `models/`, or `v2/` (conditions **c**, **d**, **e**) may map to other teams if **a** is false.  
- `.py` files (**f**) alone do not determine ownership unless paired with other facts.  

**Example**:  
`sdk/tests/payments/v1/...` → **@example/payments** (via **a**).  
`generated/models/file.py` → Check **c** and **e** if **a** is false.  
```
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Path-to-Team Mapping

**Observation from Trajectory H13:**  
A file in `sdk/tests/...` with `generated` or `models` directories (conditions **b**, **c**, and **e**) was incorrectly labeled `@example/quality`. The correct team is likely **`@example/sdk-tooling`** when:  
- **b** (path starts with `sdk/tests/`) **AND**  
- (**c** or **e** is present at any depth).  

**Unresolved Alternatives:**  
- If the file were in `sdk/src/payments/...` (condition **a**), it would map to `@example/payments`.  
- If **b** alone (without **c** or **e**) were true, the label might be `@example/quality` or `@example/core` (default).  

**Instance-Specific Guidance:**  
- Prioritize **b** (test path) **AND** (**c** or **e**) → `@example/sdk-tooling`.  
- Avoid assuming **b** alone maps to `@example/quality` (as shown by H13's incorrect submission).  
- Default to `@example/core` only if none of **a**, **b**, or (**c**/**e**) apply.  

**Cited Trajectory:** H13.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., satisfies **condition a**), the correct team is **@example/payments**, not @example/quality.  

**Supporting Trajectory ID:** H14  
**Key Evidence:**  
- The path `sdk/src/payments/v1/generated/codecs/refund_codec.py` meets **condition a** (directory after `sdk/src/` is `payments`).  
- The incorrect submission of `@example/quality` was ruled out, confirming that **condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) might influence team assignment in different cases, but they are not tested here.  
- The default team (if none of the conditions apply) remains unspecified in this example.  

**Future Guidance:**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` unless a higher-priority condition (e.g., `generated` or `models`) explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Path-Based Team Assignment**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign `@example/core`. This is supported by trajectory H15, where `sdk/src/payments/...` correctly mapped to `@example/core`.  

Other conditions:  
- If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  
- If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), assign `@example/sdk-tooling`.  
- Default to `@example/payments` if none of the above apply.  

**Unresolved Alternatives**:  
- The mapping of `condition a` to `@example/core` contradicts the intuitive expectation of `@example/payments`. This may reflect a specific organizational structure not captured by the rules.  
- No evidence yet confirms or refutes whether `@example/sdk-tooling` applies to paths with `models` (e.g., `sdk/src/payments/models/...`).  

**Instance-Specific Guidance**:  
Prioritize `condition a` (payments directory) for `@example/core`, even if it seems counterintuitive. Use the other conditions in order unless new feedback contradicts this pattern.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/` but does not contain `payments` as the immediate subdirectory, and does not include `generated`, `v2`, `models`, or end with `.py`, the default label `@example/core` is applied.  

**Supporting Trajectory:**  
- **H16**: Path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` triggered the default `@example/core` because:  
  - `a` failed (no `payments` subdirectory under `sdk/src/`).  
  - `b` failed (path starts with `sdk/src/`, not `sdk/tests/`).  
  - `c`, `d`, `e`, and `f` all failed (no `generated`, `v2`, `models`, or `.py`).  

**Unresolved Alternatives:**  
- No evidence yet confirms whether paths with `sdk/src/` but no `payments`/`generated`/`v2`/`models`/`.py` *always* default to `@example/core`.  
- Other conditions (e.g., presence of `custom` or `codecs` directories) are untested in this context.  

**Instance-Specific Guidance:**  
Default to `@example/core` unless a specific condition (a, b, c, d, e, or f) is explicitly met.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`.  

**Supporting Evidence:**  
- Trajectory H17: The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true). The incorrect submission of `@example/payments` was ruled out, implying that **b** maps to `@example/quality` instead.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm whether `sdk/tests/` paths always map to `@example/quality` or if exceptions exist.  
- The presence of `generated`, `models`, and `v2` in the path does not override condition **b** (as per the rule that earlier conditions take precedence).  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) and map them to `@example/quality` unless contradicted by explicit feedback.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the path starts with `sdk/src/payments/` and ends with `.py`, assign to `@example/payments`.  

**Observations from H18:**  
- Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py` satisfies condition **a** (directory after `sdk/src/` is `payments`) and **f** (filename ends with `.py`).  
- The incorrect submission `@example/sdk-tooling` likely prioritized condition **d** (presence of `v2`) over **a**.  
- Correct label is `@example/payments` because **a** and **f** take precedence in the ordered conditions.  

**Unresolved Alternatives:**  
- No explicit rule excludes `@example/core` or `@example/quality` in this case.  
- Future cases must confirm if `v2` or `generated/models` override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments module) and **f** (Python file) for `@example/payments`. Avoid assuming `v2` implies `@example/sdk-tooling` without explicit rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for This Instance**  
If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.  

**Observations from Trajectory H19**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`  
  - Starts with `sdk/tests/` (condition b is true).  
  - Not under `payments` (condition a is false).  
  - Filename ends in `.test.ts` (not `.py`, so condition f is false).  
- Submitted label `@example/payments` was incorrect, confirming that condition b maps to `@example/quality`, not `@example/payments`.  

**Unresolved Alternatives**  
- No evidence yet for how `sdk/src/` paths or other conditions (c, d, e) map to labels.  
- `@example/sdk-tooling` and `@example/core` remain untested in this instance.  

**Instance-Specific Guidance**  
For paths starting with `sdk/tests/`, default to `@example/quality`. For other paths, evaluate remaining conditions (e.g., `payments` directories, generated files, etc.) in order.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a path starts with `sdk/tests/` and contains a directory component `generated`, `v2`, or `models` at any depth (e.g., `sdk/tests/orders/v1/generated/...`), assign to `@example/quality`. If it starts with `sdk/tests/` but lacks these components, assign to `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Otherwise, use `@example/core`.  

**Observations:**  
- Trajectory `H20` shows that `generated` in the path (even under `orders`) triggers `@example/quality`, not `@example/sdk-tooling`.  
- The presence of `generated` (fact c) overrides the `sdk/tests/` prefix (fact b) in this structure.  

**Unresolved Alternatives:**  
- Whether `v2` or `models` (facts d, e) alone would also trigger `@example/quality` without `generated` (tested in this case).  
- How nested `payments` directories (e.g., `sdk/src/other/payments/...`) are handled (fact a).  

**Instance-Specific Guidance:**  
Prioritize fact c (generated), d (v2), or e (models) at any depth over fact b (sdk/tests/) when evaluating paths under `sdk/tests/`.
</trajectory_skill>