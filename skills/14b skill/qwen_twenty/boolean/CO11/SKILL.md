<trajectory_skill id="H01">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/payments` (satisfying condition **a**), the correct team label is `@example/payments`, even if other conditions like `v2` (condition **d**) are present. The initial submission of `@example/sdk-tooling` was incorrect because condition **a** takes precedence over other conditions.

**Rule:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`. This overrides other conditions (e.g., `v2` or `generated`) unless explicitly specified otherwise in the task structure.

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether **a** is evaluated before **d**) is critical but not explicitly defined in the task.  
- Other conditions (e.g., `models` or `generated`) may have different team mappings not tested here.  

**Example Trajectory ID:** H01
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), assign the label `@example/sdk-tooling`. This is supported by trajectory **H02**, where the path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` correctly triggered this rule. Other conditions (e.g., presence of `v2`, `generated`, or `models`) are not evaluated in this case due to the early match on **b**. Unresolved alternatives include whether other test paths (e.g., without `payments`) might fall under different teams, but current evidence does not rule this out.
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. This is confirmed by trajectory **H03**, where the path `sdk/tests/payments/v2/...` satisfies condition **a** (immediate directory after `sdk/tests/` is `payments`) and correctly maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths under `sdk/tests/` (but not `payments`) might map to `@example/quality` or `@example/sdk-tooling`, but this is untested.  
- The presence of `v2` or `generated` directories (conditions **d** or **c**) may influence other cases, but no evidence exists here.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). If false, evaluate subsequent conditions (e.g., `sdk/tests/` alone for `@example/quality`). Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of deeper directories like `v2` or file extensions like `.py`.  

**Supporting Trajectory ID:** H04  
**Unresolved Alternatives:**  
- The presence of `v2` (d) and `.py` (f) might suggest `@example/sdk-tooling`, but condition **a** takes precedence.  
- No evidence yet confirms whether `v2` or `models` (e) would override **a** in other cases.  

**Instance-Specific Guidance:**  
Prioritize **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over deeper directory components (d, e) or file types (f). Default to `@example/core` only if **a**, **b**, and **c/d/e/f** combinations all fail.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for File Ownership Assignment

**Observation:**  
When the file path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory `H05`, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`.

**Rule:**  
- **If** the path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  
- **Else if** the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign to `@example/payments`.  
- **Else if** any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign to `@example/sdk-tooling`.  
- **Else**, default to `@example/core`.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm or refute the priority of conditions **a**, **c**, **d**, or **e**.  
- The presence of `v2` in `H05` does not override `@example/quality`, suggesting **b** takes precedence over **d**.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (path starts with `sdk/tests/`) over **d** (contains `v2`) for labeling. Use the above hierarchy for future assignments.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the file is in the `payments` module (`a` is true) **and** the filename is not a `.py` file (`¬f`), default to `@example/core` unless another condition explicitly overrides it.  

**Evidence:**  
- Trajectory **H06** confirms this: the path satisfies `a` (payments module) but not `f` (filename is `.ts`), leading to the default `@example/core`.  
- No other conditions (e.g., `b`, `c`, or `d`) are met, so the default applies.  

**Unresolved Alternatives:**  
- Could `c` (generated) or `d` (v2) override this in other cases? Not ruled out by this single example.  
- The presence of `generated` in the path might imply `@example/sdk-tooling` in other contexts, but this requires further data.  

**Instance-Specific Guidance:**  
Prioritize the default `@example/core` for `payments`-module files that are not `.py` unless another condition (e.g., `b`, `c`, or `d`) is explicitly satisfied.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Induction for Path-to-Team Assignment

**Observations from Trajectory H07**  
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` was correctly labeled `@example/core`.  
- Key facts:  
  - **b** (starts with `sdk/tests/`) is **true**.  
  - **d** (contains `v2`) and **e** (contains `models`) are **true**.  
  - **a** (immediately after `sdk/src/` or `sdk/tests/` is `payments`) is **true**, but **not** the deciding factor here.  

**Provisional Rule**  
If a file path **starts with `sdk/tests/`** **and** contains either `v2` or `models` in its directory structure, assign it to `@example/core`.  

**Unresolved Alternatives**  
- The presence of `payments` (a) could imply `@example/payments`, but the example shows this is **not** the default outcome when `b` and `(d OR e)` are true.  
- The rule excludes cases where `c` (generated) or `f` (`.py` files) are present, which would trigger `@example/sdk-tooling` instead.  

**Instance-Specific Guidance**  
Prioritize the condition:  
`b AND (d OR e)` → `@example/core`  
This overrides other module-specific rules (e.g., `a`) unless explicitly contradicted by other facts.  

**Caveats**  
- This rule is derived from a single observation and may not generalize to all edge cases (e.g., nested `v2/models` in non-test paths).  
- Further testing is needed to confirm if `@example/core` is the intended team for all test files in `v2/models` directories.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill:  
If the path starts with `sdk/tests/payments` or `sdk/src/payments`, the file belongs to **@example/payments**, regardless of deeper directory components like `models`, `v1`, or `generated`.  

**Supporting trajectory**: H08 confirms this, as `sdk/tests/payments/...` triggered the correct label `@example/payments`.  

**Unresolved alternatives**:  
- Could a file in `sdk/src/payments/generated/models/...` still belong to `@example/payments`? (Yes, per rule a.)  
- What if a file in `sdk/src/payments/` is a test file (e.g., `.test.ts`)? (Still `@example/payments`, as rule a overrides other factors.)  

**Instance-specific guidance**: Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over conditions **c**, **d**, or **e**.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Observations from H09**  
If a path starts with `sdk/tests/` **and** contains any of the directory components `generated`, `v2`, or `models` **and** ends with `.py`, it maps to `@example/sdk-tooling`.  

**Evidence**  
- The path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies:  
  - `b` (starts with `sdk/tests/`)  
  - `c` (contains `generated`)  
  - `d` (contains `v2`)  
  - `f` (ends with `.py`)  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Unresolved Alternatives**  
- Other combinations of `c`, `d`, `e`, and `f` under `b` (e.g., `models` without `v2`) might also map to `@example/sdk-tooling`, but this is untested.  
- Paths under `sdk/src/` with `payments` (condition `a`) map to `@example/payments`, but this is not confirmed here.  

**Instance-Specific Guidance**  
Prioritize the rule:  
> `b AND (c OR d OR e) AND f → @example/sdk-tooling`  
If this condition is unmet, defer to other rules (e.g., `a → @example/payments`, `e AND f → @example/core`, or default to `@example/quality`).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), the team is **@example/quality**. This is confirmed by the incorrect submission of `@example/core` for trajectory **H10**, which matched this condition. Other conditions (e.g., `payments`, `generated`, `v2`, `models`) map to different teams, but this rule resolves cases where `sdk/tests/` is the prefix. Unresolved alternatives include how `generated`, `v2`, or `models` might interact with other conditions.  

**Example:**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` → **@example/quality** (not `@example/core`).
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for This Instance

**Observation:**  
If a file path contains `generated` or `models` at any depth (facts `c` or `e`), the correct team is **@example/sdk-tooling**, regardless of other conditions like `b` (starting with `sdk/tests/`). The example submission of `@example/quality` was incorrect because the presence of `generated` and `models` in the path triggered the higher-priority condition for `@example/sdk-tooling`.

**Rule Established:**  
- **Condition 1:** If the path contains `generated` OR `models` (facts `c` OR `e`), assign **@example/sdk-tooling**.  
- **Condition 2:** If the path starts with `sdk/tests/` (fact `b`) and does not satisfy Condition 1, assign **@example/quality**.  
- **Condition 3:** If the path contains `v2` (fact `d`) AND ends with `.py` (fact `f`), assign **@example/core**.  
- **Default:** Assign **@example/payments** otherwise.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether `b` takes precedence over `c`/`e`) is not fully confirmed by this example alone.  
- The role of `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`) remains untested in this case.  

**Citations:**  
- Example `H11` confirms that `generated` and `models` in the path override `b` (starting with `sdk/tests/`).  

**Instance-Specific Guidance:**  
Prioritize checks for `generated` or `models` first, then evaluate `sdk/tests/` or other conditions.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Future Cases

**Observation:**  
The path `sdk/tests/payments/v2/generated/models/refund.test.ts` was correctly labeled `@example/core`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Condition c** (`contains generated`)  
- **Condition d** (`contains v2`)  
- **Condition e** (`contains models`)  

**Rule Established:**  
If a path **starts with `sdk/tests/`** and **contains any of `generated`, `v2`, or `models`**, label it `@example/core`.  

**Unresolved Alternatives:**  
- What if a path starts with `sdk/tests/` but **does not** contain `generated`, `v2`, or `models`? (Would it fall to `@example/payments` or the default?)  
- What if a path starts with `sdk/src/payments/` (satisfies **a**) but also contains `generated` (satisfies **c**)? (Condition **a** would take precedence over **c** due to evaluation order.)  

**Instance-Specific Guidance:**  
Prioritize the **`sdk/tests/`** prefix with nested `generated`, `v2`, or `models` directories for `@example/core`. Otherwise, use the default or other conditions in order.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/tests/` **and** contains a directory named `v2` or `models` at any depth, assign to `@example/sdk-tooling`.  

**Evidence & Rationale**  
- **Trajectory H13**: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` contains `v2` and `models` directories (facts d and e). The submission `@example/quality` was incorrect, confirming that paths with `sdk/tests/` + `v2`/`models` map to `@example/sdk-tooling`.  
- **Unresolved Alternatives**: The presence of `test_` in the filename (implying tests) might suggest `@example/quality`, but the rule prioritizes `sdk/tests/` + `v2`/`models` over filename patterns.  

**Instance-Specific Guidance**  
- Prioritize conditions that match `sdk/tests/` + `v2`/`models` (fact b + d/e) before considering filename suffixes (fact f).  
- `@example/quality` is likely reserved for non-test files or other patterns not observed here.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign to `@example/payments` regardless of other factors like `generated` or `models` (conditions **c**/**e**). These directory components do not override the module ownership determined by **a**.  

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **a** (payments module) but also **c** and **e**. The incorrect submission of `@example/sdk-tooling` was ruled out, confirming that **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` would override **a** in other contexts (e.g., paths not under `payments`). Further data is needed to validate this hierarchy.  

**Future Guidance:**  
Prioritize **a** (payments module) first. Only apply **c**/**e** (generated/models) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Path to Team Assignment

**Observations from H15:**
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.py`
- Facts: `a` (sdk/src/payments), `c` (generated), `d` (v2), `f` (ends with `.py`)
- Correct label: `@example/core`

**Provisional Rule:**
- **Condition 1:** If the path starts with `sdk/tests/` **AND** ends with `.py` → `@example/quality`
- **Condition 2:** If the path contains `generated`, `v2`, or `models` **AND** is **not** in `sdk/src/payments/` → `@example/sdk-tooling`
- **Condition 3:** If the path is in `sdk/src/payments/` **AND** does **not** contain `generated`, `v2`, or `models` → `@example/payments`
- **Default:** `@example/core`

**Explanation for H15:**
- `a` is true (path starts with `sdk/src/payments/`), and `c`/`d` are true (contains `generated` and `v2`). 
- **Condition 3** (`a` and **no** `c/d/e`) is **not** met because `c`/`d` are present. 
- **Condition 2** is **not** met because the path is in `sdk/src/payments/` (so `NOT a` is false). 
- **Condition 1** is false (not in `sdk/tests/`). 
- **Default** (`@example/core`) is applied.

**Unresolved Alternatives:**
- The rule assumes `generated`, `v2`, or `models` in non-`payments` paths imply `@example/sdk-tooling`. This may require testing with other paths to confirm.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When a path starts with `sdk/tests/` and contains both `generated` and `v2` directories (e.g., `sdk/tests/orders/v2/generated/...`), the correct team is **@example/core**, not `@example/sdk-tooling`. This overrides the test directory condition (b) due to the presence of generated code and versioning, which are managed by the core team.  

**Evidence:**  
- Trajectory H16: Path includes `generated` (c) and `v2` (d), which are strong indicators of core ownership.  
- The submitted `@example/sdk-tooling` was incorrect, ruling it out for this pattern.  

**Unresolved Alternatives:**  
- If `generated` or `v2` were absent, `sdk/tests/` might default to `@example/quality` or `@example/sdk-tooling` depending on other factors.  
- No evidence yet confirms whether `@example/quality` or `@example/core` handles generated test files specifically.  

**Future Guidance:**  
Prioritize `generated` and `v2` in paths over `sdk/tests/` when assigning to core. Test files in generated/v2 contexts likely belong to core, not tooling.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path-Based Team Assignment

**Observation from H17:**  
The path `sdk/src/orders/v2/custom/models/dispatch.py` contains:  
- `v2` (fact **d**),  
- `models` (fact **e**),  
- `.py` (fact **f**).  

The submitted label `@example/sdk-tooling` was **incorrect**, ruling it out for this case. The correct label must be **@example/core**, as the presence of `v2`/`models` (facts **d** and **e**) and `.py` (fact **f**) likely triggers a condition mapping to **@example/core**.  

**Key Rule Established:**  
If a path includes **`v2` or `models`** (facts **d** or **e**) **and** ends with `.py` (fact **f**), assign to **@example/core**.  

**Unresolved Alternatives:**  
- The exact condition ordering (e.g., whether `v2`/`models` alone or combined with `.py` triggers this rule) remains unclear.  
- No evidence yet links `v2`/`models` to **@example/quality** or **@example/payments**.  

**Future Guidance:**  
For paths with `v2`/`models` and `.py`, prioritize **@example/core** unless other conditions (e.g., `payments` in the correct directory) override it.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill:**  
If the path contains `generated`, `v2`, or `models` (conditions c, d, or e), assign `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) and ends with `.py` (condition f), assign `@example/payments`. If the path starts with `sdk/tests/` (condition b) and no other conditions apply, assign `@example/quality`. Default to `@example/core` if none apply.  

**Evidence:**  
- Trajectory H18: Path includes `generated` (c) → `@example/sdk-tooling` is correct.  
- Unresolved: Whether `sdk/tests/payments/` (a) or `sdk/tests/` (b) alone would override c/d/e if they were absent.  

**Instance-Specific Guidance:**  
Prioritize c/d/e over a/b. Use `@example/sdk-tooling` for generated/v2/models files, even if they are in `payments` or `tests`.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Future Cases:**

If a file path starts with `sdk/src/` and does **not** contain `payments`, `tests`, `generated`, `v2`, or `models` in any directory component, **avoid** using `@example/core` as the label. The example submission `H19` shows that `@example/core` was incorrect for such a path, but the correct label remains unresolved among `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. Further data is needed to distinguish between these alternatives.  

**Unresolved Alternatives:**  
- `@example/payments` (requires `payments` in the directory structure).  
- `@example/quality` (no explicit rule links this to the observed path).  
- `@example/sdk-tooling` (could be inferred if `generated`, `v2`, or `models` were present, but they were not here).  

**Cite:** Example `H19` confirms `@example/core` is invalid for this pattern.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a file path contains `generated` or `v2` directories (conditions c or d), and is not under `payments` (rule a), assign to `@example/sdk-tooling`.  

**Observations from H20:**  
- Path starts with `sdk/src/orders/` → rule a fails (not `payments`).  
- Contains `v2` and `generated` directories → conditions c/d are true.  
- Filename ends in `.ts` → condition f is false.  
- Submission of `@example/payments` was incorrect, ruling out rule a as the basis for labeling.  

**Unresolved Alternatives:**  
- No evidence yet links `orders` directory to `@example/core` or `@example/quality`.  
- Need more data to confirm if `generated`/`v2` consistently maps to `@example/sdk-tooling`.  

**Future Guidance:**  
Prioritize conditions c/d (generated/v2) over filename or deeper directory structure when rule a fails. Default to `@example/sdk-tooling` for synthetically generated code.
</trajectory_skill>