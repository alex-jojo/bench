<trajectory_skill id="H01">


### Skill:  
**When a file path includes both `v2` and `models` directories, and the filename is not `.py`, the team is not `@example/payments`.**  

This observation is derived from **trajectory H01**, where the path `sdk/src/payments/v2/custom/models/refund.ts` was incorrectly labeled as `@example/payments`. The presence of `v2` and `models` (conditions **d** and **e**) likely overrides the `payments` module detection (condition **a**) in this case, suggesting a different team ownership.  

**Unresolved alternatives**:  
- Whether `v2`/`models` always maps to a specific team (e.g., `@example/core` or `@example/sdk-tooling`) remains untested.  
- The role of `.ts` vs `.py` (condition **f**) in team assignment is unclear but may be relevant.  

**Instance-specific guidance**:  
- Prioritize conditions involving `v2`, `models`, or `generated` if they appear in the path, even if `payments` is present.  
- Confirm if `.ts` files in `models` directories consistently map to a non-`payments` team.
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill for Path-to-Team Mapping**

- **Observation**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) directly map to `@example/payments`, regardless of deeper components like `v2` or `models`.  
- **Evidence**: Trajectory H02 confirms this: `sdk/src/payments/v2/...` was correctly labeled `@example/payments`.  
- **Unresolved Alternatives**: Could a path like `sdk/src/payments/generated/models/...` (satisfying **a**, **c**, and **e**) still map to `@example/payments`? The rules do not exclude this, but no feedback exists to confirm or refute it.  
- **Guidance**: Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only if **a** is false, check subsequent conditions (e.g., **b**, **c**, **d**, **e**, **f**). Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Path-Based Team Assignment

**Observation:**  
When a file path starts with `sdk/tests/` **and** contains the directory `generated` or `models` (at any depth), the correct team label is **`@example/payments`**. This is confirmed by the submission in **H03**, where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` matched these conditions and was correctly labeled `@example/payments`.

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains either `generated` or `models` (any depth), assign **`@example/payments`**.

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions is not fully specified, but this rule aligns with the feedback.  
- Other combinations (e.g., `sdk/src/` with `payments`, or `v2` with `.py`) may map to different labels but are not tested here.  

**Future Guidance:**  
For paths in `sdk/tests/` with `generated` or `models`, prioritize `@example/payments`. For other cases, further conditions (e.g., `v2`, `models`, or `.py`) may override this rule.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Path-to-Team Mapping

**Observation**:  
When a file path contains both `generated` and `v2` directories (facts **c** and **d**), the team is **not** `@example/payments`. This is confirmed by the incorrect submission in **trajectory H04**, where the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` (containing `v2` and `generated`) was incorrectly labeled as `@example/payments`.

**Unconfirmed Alternatives**:  
- The correct team for paths with `generated` and `v2` could be `@example/sdk-tooling` or `@example/core`, but this requires further evidence.  
- No rule has been established for paths with only `generated` or only `v2` (e.g., `sdk/src/payments/models/file.py` would require separate evaluation).

**Actionable Guidance**:  
- If a path includes **both** `generated` and `v2`, **exclude** `@example/payments` as the team.  
- Investigate other conditions (e.g., `models`, `tests`, or filename patterns) to determine the correct team in such cases.  

**Unresolved**:  
- The exact mapping for paths with `generated` and `v2` remains ambiguous without additional feedback.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for File Ownership Determination

**Observation:**  
The path `sdk/src/orders/v2/custom/models/dispatch.py` was correctly labeled as `@example/payments`. This path does **not** satisfy condition `a` (the immediate directory after `sdk/src/` is not `payments`). However, it contains directories `v2` (d) and `models` (e), and the filename ends with `.py` (f). Despite this, the label `@example/payments` was confirmed as correct, suggesting that the presence of `v2` and `models` in the path may override other conditions.

**Key Inference:**  
- **Condition `a`** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is **not** the only path to `@example/payments`.  
- The presence of `v2` and `models` (d and e) **combined with** a `.py` filename (f) **may** map to `@example/payments` in some cases, despite the rules implying `@example/sdk-tooling` for such conditions.  
- This indicates that the rules may prioritize `@example/payments` when `v2`/`models` are present **and** the file is in a `sdk/src/` subtree, even if `payments` is not the immediate directory.

**Unresolved Alternatives:**  
- The example may suggest an exception to the rule where `@example/payments` is assigned when `v2`/`models` are present in `sdk/src/` paths, but this contradicts the explicit rule for `a`.  
- The correct label could still be `@example/sdk-tooling`, and the example feedback might be incorrect. However, the feedback explicitly states it was correct, so this must be reconciled.

**Instance-Specific Guidance:**  
- If a path in `sdk/src/` contains `v2` or `models` directories and ends with `.py`, **tentatively assign** `@example/payments` **unless** the immediate directory after `sdk/src/` is explicitly `payments`.  
- This overrides the expected `@example/sdk-tooling` assignment for `v2`/`models` in `sdk/src/` paths.  
- Further validation is needed to confirm whether this is a rule or an anomaly in the training data.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for This Instance

**Observation:**  
Paths starting with `sdk/tests/` are consistently assigned to `@example/quality`, even if they contain other elements like `v2`, `models`, or `.py` files. The presence of these elements does not override the primary condition of starting with `sdk/tests/`.

**Supporting Trajectory ID:**  
- H06: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` → Correctly labeled `@example/quality`.

**Guidance for Future Cases:**  
- If a path starts with `sdk/tests/`, assign it to `@example/quality` **without further checks**.  
- Unresolved alternatives: Whether other conditions (e.g., `v2`, `models`, or `.py`) influence this assignment remain untested. However, the evidence rules out the need for them in this specific case.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directories like `generated`, `models`, or `v1`.  

**Evidence from Trajectory H07:**  
- Path: `sdk/src/payments/v1/generated/models/refund.ts`  
- Condition **a** is satisfied (immediate directory after `sdk/src/` is `payments`).  
- The presence of `generated` and `models` (conditions **c** and **e**) does **not** override condition **a**.  
- The incorrect label `@example/sdk-tooling` was submitted, but the correct label is `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` directories would override condition **a** in other cases.  
- The order of conditions (e.g., whether **a** is checked before **c**/**e**) is critical but unspecified in the task structure.  

**Future Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only consider **c**, **d**, or **e** if **a** is false.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for File Path to Team Mapping

**Observation:**  
Paths starting with `sdk/tests/` are assigned to `@example/quality`. This is confirmed by the correct submission in trajectory `H08`, where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` matched condition **b** (path starts with `sdk/tests/`) and was labeled `@example/quality`.

**Provisional Rule:**  
- **Condition 2:** If the path starts with `sdk/tests/`, assign to `@example/quality`.  
- **Condition 1:** If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
- **Condition 3:** If any directory in the path contains `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.  
- **Default:** Assign to `@example/core` if none of the above apply.  

**Unresolved Alternatives:**  
- The order of conditions (e.g., whether `generated`, `v2`, or `models` override `sdk/tests/` paths) is not tested in this example.  
- No evidence yet confirms how `@example/core` is triggered.  

**Supporting Trajectory:**  
- `H08` confirms `sdk/tests/` → `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), the owning team is **@example/payments**, regardless of other components like `generated`, `models`, or `v2`. The presence of these subdirectories does not override the primary `payments` module designation.  

**Supporting Trajectory ID:** H09  
**Unresolved Alternative:** While `generated`, `models`, and `v2` might suggest tooling or infrastructure concerns, the explicit `payments` directory in `sdk/src/` takes precedence per the rules. The default `@example/core` is only used if none of the conditions apply.  

**Future Guidance:**  
Always prioritize condition **a** (immediate `payments` directory under `sdk/src/`) for labeling. Subdirectories like `generated` or `models` do not change the module ownership.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Path-based Team Assignment for SDK Tests

**Observation:**  
For paths starting with `sdk/tests/` (condition **b**), the team is **@example/quality**, **regardless of other components** like `models` or `.py` files. This overrides other potential conditions (e.g., `models` in the path or `.py` filename) that might otherwise map to **@example/sdk-tooling**.

**Evidence:**  
- Trajectory **H10** shows that a path starting with `sdk/tests/` (`sdk/tests/orders/v1/custom/models/test_dispatch.py`) was incorrectly labeled **@example/core**.  
- The correct label is **@example/quality**, as condition **b** (path starts with `sdk/tests/`) is the first true condition in the evaluation order.  

**Unresolved Alternatives:**  
- If **condition b** were not true (e.g., path starts with `sdk/src/`), further checks (e.g., `models` or `.py`) would determine the label.  
- However, in this instance, **condition b** is definitive for paths in `sdk/tests/`.  

**Instance-specific Guidance:**  
Always prioritize **condition b** (paths starting with `sdk/tests/`) and assign **@example/quality**. Other conditions (e.g., `models` or `.py`) are irrelevant for this category.  

**Example:**  
- `sdk/tests/...` → **@example/quality**  
- `sdk/src/payments/...` → **@example/payments** (via condition a)  
- `.../models/...` or `.py` files → Only relevant if **condition b** is false.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill for File Ownership Assignment**

- **If** the path starts with `sdk/tests/`, assign `@example/quality`.  
  *(Supported by trajectory H11: "sdk/tests/payments/v1/generated/codecs/test_refund_codec.py" → @example/quality.)*  

- **Else if** the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.  

- **Else if** any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py`, assign `@example/sdk-tooling`.  

- **Default** to `@example/core` otherwise.  

**Unresolved Alternatives**:  
- No evidence yet confirms whether `@example/core` applies to non-test files outside `payments` or generated code.  
- No examples yet distinguish between `@example/payments` and `@example/sdk-tooling` for files in `sdk/src/payments/` vs. `sdk/src/models/`.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill:  
If a file path contains the directory `v2` at any depth, it is assigned to `@example/payments`.  

**Supporting Trajectory**:  
- **H12**: Path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` contains `v2` → labeled `@example/payments` (correct).  

**Unresolved Alternatives**:  
- The rule may conflict with other conditions (e.g., `sdk/src/payments/...` for `@example/payments`).  
- No evidence yet confirms whether `v2` alone overrides other directory structures.  

**Instance-Specific Guidance**:  
Prioritize `v2` presence in the path for `@example/payments` unless a stricter condition (e.g., immediate `payments` directory) applies.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a path starts with `sdk/src/payments/` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`), **condition a** is satisfied. This directly maps to the `@example/payments` team, regardless of deeper directory components or filename extensions (like `.py` in condition f).  

**Key Evidence:**  
- Trajectory **H13** confirms that paths under `sdk/src/payments/` **must** map to `@example/payments`, not `@example/core` or other teams.  
- Condition a takes precedence over conditions f (`.py` files) or others.  

**Unresolved Alternatives:**  
- No evidence yet rules out edge cases where `payments` appears deeper in the path (e.g., `sdk/src/other/payments/...`). However, the current rule explicitly requires `payments` to be the immediate subdirectory of `sdk/src/` or `sdk/tests/`.  

**Future Guidance:**  
Always prioritize **condition a** when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`. Use `@example/payments` for such paths.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
When the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the correct submission in **trajectory H14** (`sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` → `@example/quality`).

**Rule:**  
If the path starts with `sdk/tests/` (condition **b**), assign `@example/quality`. This takes precedence over other conditions (e.g., presence of `payments`, `generated`, `v2`, or `models` directories). If none of the conditions apply, default to `@example/payments`.

**Unresolved Alternatives:**  
- It is unclear how `sdk/src/` paths are handled (e.g., whether they map to `@example/payments` or another team).  
- The role of `generated`, `v2`, or `models` directories in other contexts remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking if the path starts with `sdk/tests/` first. If true, assign `@example/quality`. Otherwise, evaluate deeper directory components (e.g., `generated`, `v2`, `models`) and fall back to `@example/payments` if no conditions match.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If a file path starts with `sdk/tests/` (condition **b**) and does **not** have `payments` as the immediate subdirectory under `sdk/src/` or `sdk/tests/` (violating condition **a**), then **@example/payments** is incorrect. The presence of `v2` (condition **d**) in the path suggests the file may relate to SDK tooling or version-specific tests, but this requires further validation.  

**Supporting Trajectory ID:** H15  
**Unresolved Alternatives:**  
- Could `v2` in the path imply `@example/core`?  
- Does `test_dispatch_codec.py` (condition **f**) indicate `@example/quality`?  

**Instance-Specific Guidance:**  
Prioritize condition **a** (check for `payments` directory) first. If false, evaluate `sdk/tests/` (condition **b**) and consider team labels like `@example/sdk-tooling` or `@example/quality` based on contextual clues (e.g., `v2`, test files). Avoid assuming `@example/payments` unless the path strictly matches condition **a**.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
In trajectory `H16`, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was incorrectly labeled `@example/core`. The presence of the directory `generated` (fact **c**) in the path indicates a connection to code generation infrastructure, which aligns with the `@example/sdk-tooling` team's domain.

**Rule Established:**  
If a path contains the directory component `generated` (fact **c**), assign the label `@example/sdk-tooling`. This overrides other conditions (e.g., `@example/core` for `.py` files or `@example/payments` for `payments`-related paths).

**Unresolved Alternatives:**  
- The presence of `v1` (fact **d**) or `orders` (not a fact) could imply other team ownerships, but no evidence supports this.  
- The `codecs` filename suggests utility code, which might also align with `@example/sdk-tooling` or `@example/core`, but `generated` takes precedence here.

**Instance-Specific Guidance:**  
Prioritize fact **c** (`generated` directory) when evaluating paths. If true, assign `@example/sdk-tooling`. Otherwise, proceed to evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill

**If the filename ends with `.py` (condition f), assign to `@example/core` unless the path starts with `sdk/tests/` (condition b) or contains `generated`, `v2`, or `models` (conditions c, d, e).**  

**Observation from H17:**  
- Path: `sdk/src/payments/v2/custom/models/refund.py`  
- Condition **f** is true (`.py` filename).  
- Earlier conditions (b, c/d/e) are false (not in `sdk/tests/`, no `generated` directory).  
- Default is `@example/core`.  

**Unresolved Alternatives:**  
- Could a deeper directory (e.g., `models`) override `.py`? Not in this case, as conditions are evaluated in order (b → c/d/e → f).  
- Why isn’t `payments` (condition a) prioritized? It appears **a** is not part of the three conditions in this instance.  

**Instance-Specific Guidance:**  
- Prioritize `sdk/tests/` (quality) > `generated`/`v2`/`models` (tooling) > `.py` (core).  
- Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill:**  
If the file path contains the `generated` directory, assign to `@example/quality`.  

**Observations:**  
- Trajectory H18 confirms that `generated` in the path (`sdk/tests/payments/v2/generated/...`) maps to `@example/quality`.  
- Other conditions (e.g., `sdk/tests/` or `payments`) are not part of the active rules for this instance, as the `generated` directory takes precedence.  

**Unresolved Alternatives:**  
- It is unclear if `v2` or `models` directories (conditions d/e) would override `generated` in other cases, as this example does not test them.  
- The role of `@example/sdk-tooling` or `@example/core` remains undefined in this instance.  

**Instance-Specific Guidance:**  
Prioritize `generated` (condition c) in the evaluation order for this instance.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for This Instance

**Observation:**  
When a file path contains a `models` directory component (fact **e**) and does **not** meet the earlier conditions (e.g., no `payments` directory after `sdk/src/` or `sdk/tests/` (fact **a**), and not starting with `sdk/tests/` (fact **b**)), the correct team is **`@example/core`**, not `@example/sdk-tooling`.

**Supporting Evidence:**  
- **Trajectory H19** shows that a path with `models` (fact **e**) and no `payments` or `tests` prefix was incorrectly labeled as `@example/sdk-tooling`.  
- The feedback indicates `@example/sdk-tooling` is invalid for this case, ruling it out as the correct team.  
- The presence of `models` (fact **e**) likely maps to **`@example/core`** as a fallback when other conditions (a, b) are unmet.  

**Unresolved Alternatives:**  
- No explicit rule yet ties `models` to `@example/core` definitively. Other conditions (e.g., `v2` or `generated`) could also map to `@example/sdk-tooling`, but this case clarifies that `models` alone does not.  
- Further examples are needed to confirm whether `models` consistently maps to `@example/core` or if other factors (e.g., filename type, deeper directory structure) influence the outcome.  

**Instance-Specific Guidance:**  
For paths containing `models` (fact **e**) and not meeting **a** or **b**, assign **`@example/core`** unless additional conditions (e.g., `generated`, `v2`) override it.
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill for Instance H20**  
If the path starts with `sdk/tests/payments/` and contains the `generated` or `models` directories, the team is **@example/payments** (not @example/sdk-tooling).  

**Observations from H20**:  
- The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`) and **b** (starts with `sdk/tests/`).  
- It also includes **c** (`generated`) and **e** (`models`).  
- The incorrect submission of `@example/sdk-tooling` suggests that **a** (and possibly **b**) maps to **@example/payments**, not tooling.  

**Unresolved Alternatives**:  
- Could **c** (generated) and **e** (models) imply **@example/core** or **@example/quality**?  
- No evidence rules out **@example/quality** for test files, but **a** and **b** strongly align with **@example/payments**.  

**Instance-Specific Guidance**:  
Prioritize **a** (payments directory) and **b** (test files) for **@example/payments**. Avoid assuming **@example/sdk-tooling** for generated/test files in payments.
</trajectory_skill>