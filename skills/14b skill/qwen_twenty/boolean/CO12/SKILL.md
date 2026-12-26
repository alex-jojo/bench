<trajectory_skill id="H01">


### Provisional Skill for Path-to-Team Mapping

**Observation**:  
Files containing a directory component `generated` at any depth are assigned to `@example/core`. This is supported by trajectory **H01**, where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` included `generated` and was correctly labeled `@example/core`.

**Untested Possibilities**:  
- Whether `generated` alone overrides other conditions (e.g., `models`, `v2`, or `payments`).  
- Whether files in `sdk/tests/` with `generated` would also map to `@example/core` (not confirmed here).  

**Resolved Rules**:  
- **`@example/core`** is triggered if any directory component is `generated`.  
- Other conditions (e.g., `payments`, `models`, `v2`) are not tested in this case.  

**Future Guidance**:  
Prioritize checking for `generated` in any directory. If absent, evaluate other conditions (e.g., `payments` in `sdk/src/` or `sdk/tests/`). Default to `@example/core` if unresolved.
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill:**  
If a file ends with `.py` (fact **f**) and does **not** contain any directory named `generated`, `v2`, or `models` (facts **c**, **d**, **e**), and is **not** in the `payments` module (fact **a**) or `tests` (fact **b**), it is owned by **@example/sdk-tooling**.  

**Evidence:**  
- Trajectory **H02** confirms that a `.py` file in `sdk/src/orders/v1/...` (no `payments`, `tests`, `generated`, `v2`, or `models`) maps to **@example/sdk-tooling**.  
- The conditions **a**, **b**, **c**, **d**, **e**, **f** are all used exactly once in the logic (e.g., **f** triggers **sdk-tooling** when **c**, **d**, **e** are false and **a**, **b** are false).  

**Unresolved Alternatives:**  
- Files in `payments` (fact **a**) or `tests` (fact **b**) may still require clarification for edge cases (e.g., a `.py` file in `sdk/src/payments/` with no `generated`, `v2`, or `models`).  
- The role of **c**, **d**, **e** in other contexts (e.g., files in `generated/` with `.py` extensions) remains untested.  

**Instance-Specific Guidance:**  
Prioritize **f** (`.py`) and exclude **c**, **d**, **e** (generated/v2/models) to assign to **@example/sdk-tooling** unless **a** (payments) or **b** (tests) applies.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance-Specific Labeling

**Observations from Trajectory H03:**
- The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` contains the directory `generated` (fact **c**).
- The submitted label `@example/core` was marked incorrect.
- The presence of `generated` suggests the file is part of code generation, which may align with the `@example/sdk-tooling` team.

**Rule Deduction:**
- **Fact c (generated)** is true in this case.
- The default label (`@example/core`) is invalid for paths containing `generated`.
- The correct label for paths with `generated` is **@example/sdk-tooling**.

**Unresolved Alternatives:**
- No other facts (e.g., `v1`, `codecs`, or `orders`) directly map to a team in this instance.
- The absence of `models` (fact **e**) or `v2` (fact **d**) excludes other potential team mappings.

**Instance-Specific Guidance:**
- **If a path contains the directory `generated`**, assign the label `@example/sdk-tooling`.
- Avoid using the default `@example/core` for such paths.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Path-Based Team Assignment**

- **Observation**: When a file path includes both `v2` and `models` directories **and** ends with `.py`, it is assigned to `@example/sdk-tooling`.  
- **Supporting Trajectory**: H04 (`sdk/src/orders/v2/custom/models/dispatch.py`) satisfies `v2`, `models`, and `.py`, and was correctly labeled `@example/sdk-tooling`.  
- **Unresolved Alternatives**:  
  - Could `v2` or `models` alone trigger this label? Not confirmed (no counterexamples).  
  - Could other combinations (e.g., `generated` + `.py`) also map to `@example/sdk-tooling`? Untested.  
- **Default Behavior**: If none of the conditions match, default to `@example/core`.  

**Guidance for Future Cases**:  
Check for `v2` and `models` in any directory depth **and** a `.py` filename first. If true, assign to `@example/sdk-tooling`. Otherwise, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, the team is `@example/core` unless the path directly belongs to `payments` (i.e., `sdk/src/payments/` or `sdk/tests/payments/`). However, this rule is untested for cases where `payments` and `generated/models/v2` coexist.  

**Observations from H05:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Conditions:  
  - `a` (directory after `sdk/tests/` is `payments`) is **true**.  
  - `b` (starts with `sdk/tests/`) is **true**.  
  - `c` and `e` (contains `generated` and `models`) are **true**.  
- Despite `a` and `b` being true, the correct label was `@example/core`, implying that paths with `generated/models/v2` in `tests/payments` default to `@example/core` (possibly overriding `a`/`b`).  

**Unresolved Alternatives:**  
- Does `a` (payments directory) take precedence over `c`/`e` (generated/models/v2)? The example suggests not.  
- Is the presence of `generated/models/v2` in `tests` a definitive signal for `@example/core`? This requires further testing.  

**Instance-Specific Guidance:**  
For paths in `sdk/tests/payments/` with `generated`, `v2`, or `models`, default to `@example/core` unless explicitly overridden by a more specific rule.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill

**Observation:** When the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/quality`. This is supported by trajectory **H06**, where the path `sdk/src/payments/v1/custom/codecs/refund_codec.py` was correctly labeled as `@example/quality`.

**Unresolved Alternatives:**  
- The mapping between `payments` directory and `@example/quality` may not be universal; other paths under `payments` might fall under different teams.  
- The presence of `.py` (condition f) or other directory components (e.g., `v1`, `custom`) could influence the label but were not tested in this case.  

**Instance-Specific Guidance:**  
- Prioritize the `payments` directory in `sdk/src/` or `sdk/tests/` as a strong indicator for `@example/quality`.  
- If the path includes `generated`, `v2`, or `models` (conditions c, d, e), defer to `@example/sdk-tooling`.  
- Default to `@example/core` if none of the above apply.  

**Example:**  
- `sdk/src/payments/...` → `@example/quality`  
- `sdk/tests/payments/...` → `@example/quality`  
- `sdk/src/generated/...` → `@example/sdk-tooling`  
- `sdk/src/core/...` → `@example/core`
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for This Instance

**Observation:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct label is `@example/payments`. This is confirmed by trajectory **H07**, where the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.  
- **Untested possibilities:** Whether other conditions (e.g., `generated`, `v2`, or `models` directories) override this rule are not confirmed by this trajectory.  
- **Evidence rules out:** No other label (e.g., `@example/quality`, `@example/sdk-tooling`) is supported for this pattern.  

**Future Guidance:**  
- For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  
- If a path matches **a** and **b** (e.g., `sdk/tests/payments/...`), prioritize **a** as the first condition.  
- Unresolved: Whether deeper directories (e.g., `generated`, `v2`) affect this rule in other cases.  

**Supporting Trajectory:**  
- **H07** confirms the rule for `sdk/tests/payments/...`.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Induction

**Observation**: The path `sdk/tests/payments/v2/generated/models/test_refund.py` was labeled `@example/core` correctly. This path meets the following conditions:
- **Condition 1**: Starts with `sdk/tests/` (b) and contains `generated`, `v2`, `models` (c, d, e) **and** ends with `.py` (f). This combination maps to `@example/core`.
- **Condition 2**: If the path starts with `sdk/src/` or `sdk/tests/` and the directory is `payments` (a), and ends with `.py` (f), it maps to `@example/payments`.
- **Condition 3**: If the file ends with `.py` (f) but doesn’t meet the above, it maps to `@example/sdk-tooling`.

**Conclusion**:  
When a file is in the `sdk/tests/` directory under `payments` and includes `generated`, `v2`, and `models` directories **and** ends with `.py`, label it `@example/core`. This overrides other conditions (e.g., `@example/payments`) due to the specific presence of generated test infrastructure.

**Unresolved Alternatives**:  
- Could `generated`, `v2`, and `models` in `sdk/src/` (not `tests`) map to a different team? Not tested here.  
- Does the presence of `generated` alone (without `v2`/`models`) affect the label? Unconfirmed.  

**Instance-Specific Guidance**:  
Prioritize files in `sdk/tests/payments/...` with `generated`, `v2`, and `models` as `@example/core`. If unsure, check for `.py` extension and fallback to `@example/sdk-tooling` or `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, assign `@example/quality`. If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`. Default to `@example/core`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies **a** (starts with `sdk/tests/payments`) and **b** (starts with `sdk/tests/`).  
- However, the correct label is **not** `@example/sdk-tooling` (as per feedback), confirming that **a** takes precedence over **b** and **c/d/e**.  
- The presence of `generated`, `v2`, and `models` (facts c, d, e) does **not** override **a** in this case.  

**Unresolved Alternatives:**  
- The mapping between conditions and labels for **b** and **c/d/e** remains ambiguous.  
- The default label (`@example/core`) is untested here.  

**Cite:** H09 confirms that **a** > **b** > **c/d/e** in priority.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the file path starts with `sdk/tests/`, assign the label `@example/sdk-tooling`.  

**Supporting Evidence:**  
Trajectory H10 confirms this rule: the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, and the correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Other paths under `sdk/tests/` (e.g., `sdk/tests/payments/...`) might also fall under `@example/sdk-tooling`, but this has not been tested.  
- Conditions involving `generated`, `v2`, or `models` (facts c, d, e) are not triggered here but remain valid for other cases.  

**Guidance:**  
Prioritize checking if the path starts with `sdk/tests/` first. If true, assign `@example/sdk-tooling` immediately.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Induction for Path Labeling**

**Observation from H11:**  
The path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` includes a `generated` directory (satisfies **c**) and starts with `sdk/tests/` (satisfies **b**). The submitted label `@example/quality` was **incorrect**, confirming that **c** (presence of `generated`) takes precedence over **b** (starting with `sdk/tests/`).

**Provisional Skill:**  
If a path contains any directory component matching `generated`, `v2`, or `models` (at any depth), label it `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, label it `@example/quality`. If neither applies, default to `@example/core`.  

**Key Evidence:**  
- **H11** confirms `generated` overrides `sdk/tests/` for labeling.  
- Unresolved: How `v2` or `models` interact with other conditions (e.g., `sdk/src/payments/`).  

**Future Guidance:**  
Prioritize **c, d, e** (generated, v2, models) over **b** (sdk/tests/) when evaluating conditions. Use `@example/sdk-tooling` for paths with any of these directories.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Path-to-Team Mapping

**Observation**: When a file path starts with `sdk/tests/`, the correct team is **@example/quality**, not **@example/payments**. This is established by the feedback for trajectory H12, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled as `@example/payments`. Since the path satisfies condition **b** (starts with `sdk/tests/`), the team should be **@example/quality**.

**Rule**:  
If a file path **starts with `sdk/tests/`**, assign it to **@example/quality**.  
This overrides other conditions (e.g., presence of `models` or `.py` files) because condition **b** takes precedence in the evaluation order.

**Unresolved Alternatives**:  
- Could there be a scenario where `sdk/tests/` paths belong to **@example/sdk-tooling** or **@example/core**?  
  - Unlikely, as tests are typically managed by the **quality** team.  
- What if a path has both `sdk/tests/` and `payments/`?  
  - Condition **a** would take precedence, but this case does not apply here.  

**Supported by**: Trajectory H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for This Instance

**Observation:**  
When a file path contains the directory component `v2` (fact **d**), the team owning the file is **@example/sdk-tooling**. This is supported by the trajectory `H13`, where the path `sdk/src/orders/v2/...` included `v2` and the incorrect submission of `@example/payments` was ruled out. The presence of `v2` directly maps to `@example/sdk-tooling` in this context.

**Unresolved Alternatives:**  
- Other combinations of facts (e.g., `generated` or `models`) might map to different teams, but no evidence exists for this case.  
- The role of `@example/core` remains untested in this trajectory.  

**Instance-Specific Guidance:**  
Prioritize fact **d** (`v2` in the path) to assign `@example/sdk-tooling`. Avoid assuming `@example/payments` unless the path explicitly starts with `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If a file path contains a `v2` directory component at any depth, the owning team is `@example/sdk-tooling`, even if the path also includes `payments` under `sdk/src/`. This overrides the `payments` directory rule.  

**Supporting Trajectory:**  
- **H14** confirms that `v2` in the path (`sdk/src/payments/v2/...`) takes precedence over the `payments` module rule, leading to the correct label `@example/sdk-tooling` instead of `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet determines how `generated` or `models` directories interact with other conditions.  
- The role of `@example/core` remains untested in this instance.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the file path contains any of the directories `generated`, `v2`, or `models` **and** the filename does **not** end with `.py`, assign `@example/quality`. This overrides other conditions like `sdk/src/payments` unless the path excludes all three directories (`generated`, `v2`, `models`).  

**Evidence:**  
- **H15** confirms that a path with `v2` and `models` (conditions `d` and `e`) and a `.ts` file (not `f`) maps to `@example/quality`.  
- The presence of `a` (sdk/src/payments) does not override this rule in this case, suggesting that `c`, `d`, or `e` take precedence when combined with `¬f`.  

**Unresolved Alternatives:**  
- Could `a` (sdk/src/payments) alone map to `@example/payments` if `c`, `d`, and `e` are absent?  
- Does `f` (`.py` files) always map to `@example/sdk-tooling` regardless of other conditions?  

**Future Guidance:**  
Prioritize checking for `c`, `d`, or `e` **and** `¬f` first. If met, assign `@example/quality`. Otherwise, evaluate `a` or `f` for other labels.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill Induction for Instance H16**

**Observation:**  
Path: `sdk/src/payments/v1/custom/models/refund.ts`  
Submitted label: `@example/sdk-tooling` (incorrect)  
Correct label: `@example/payments`  

**Key Inference:**  
- **Condition a** is satisfied: The path starts with `sdk/src/payments/`, making the module explicitly **payments**.  
- **Condition b** (starts with `sdk/tests/`) is false.  
- **Condition 3** (any occurrence of `generated`, `v2`, or `models`) is irrelevant here because **condition a** is evaluated first and takes precedence.  

**Rule Established:**  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of later directory components (e.g., `models`, `v1`) or file type (e.g., `.ts`).  

**Unresolved Alternative:**  
The presence of `models` might suggest a different team, but the priority of condition a overrides this. No evidence rules out `@example/payments` as the correct label here.  

**Future Guidance:**  
Always prioritize **condition a** (immediate `payments` directory under `sdk/src` or `sdk/tests`). Ignore later components like `models` or `v1` unless condition a is false.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Future Cases
If the path starts with `sdk/tests/` **and** contains a `models` directory component at any depth, assign to `@example/quality`.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
If neither applies, default to `@example/core` unless another condition (e.g., `generated` or `v2`) explicitly matches a team.

**Supporting Evidence**:  
- Trajectory H17: `sdk/tests/payments/v1/custom/models/refund.test.ts` contains `models` (satisfies **e**) and starts with `sdk/tests/` (satisfies **b**). The correct label is `@example/quality`, not `@example/payments`.  
- This overrides the earlier assumption that `payments` in the path implies `@example/payments`.  

**Unresolved Alternatives**:  
- What if `models` is nested under `generated` or `v2`? (e.g., `generated/models/file.py`)  
- Does `v2` or `generated` ever override `models` in determining the team?  

**Instance-Specific Guidance**:  
Prioritize `@example/quality` for test files with `models` in their path, even if they are under `payments`.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the path starts with `sdk/tests/` **and** the directory immediately after `sdk/tests/` is `payments`, assign to `@example/payments`.  

**Supporting Trajectory:**  
- H18: Path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` meets both conditions (starts with `sdk/tests/` and has `payments` as the next directory), and the correct label was `@example/payments`.  

**Unresolved Alternatives:**  
- Could `v2` (fact d) or other directory components affect the team assignment? Not ruled out by this example.  
- What if the path starts with `sdk/src/payments/` instead of `sdk/tests/`? Not tested here.  

**Instance-Specific Guidance:**  
Prioritize paths starting with `sdk/tests/` and containing `payments` as the immediate subdirectory for `@example/payments`. Other conditions (e.g., `generated`, `models`, `v2`) are not decisive in this case.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
The path `sdk/src/orders/v2/generated/models/dispatch.ts` contains the directory components `v2`, `generated`, and `models` (conditions c, d, e). The submission `@example/sdk-tooling` was marked incorrect, indicating that these components do **not** map to `@example/sdk-tooling`. Instead, the correct team is likely `@example/core` (as the presence of `generated`, `v2`, and `models` may indicate code generation or infrastructure work, which aligns with core SDK tooling).

**Rule Established:**  
If a path contains **any** of the directory components `generated`, `v2`, or `models` at any depth, assign to `@example/core`. This overrides other conditions (e.g., `@example/sdk-tooling`).

**Unresolved Alternatives:**  
- Could the presence of `v2` or `models` indicate a different team (e.g., `@example/payments`)? No evidence supports this; the `payments` condition (a) was not met.  
- Could `@example/quality` be relevant? No, as the path does not start with `sdk/tests/` (condition b).  
- Could the file type (`.ts`) override the rule? No, the rule applies regardless of file extension.  

**Instance-Specific Guidance:**  
For paths with `generated`, `v2`, or `models`, prioritize `@example/core`. Default to `@example/sdk-tooling` only if none of these components are present and other conditions (a, b) are unmet.  

**Supporting Trajectory ID:** H19.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a file path starts with `sdk/tests/` (condition **b**) and contains the `generated` directory (condition **c**), but does **not** include `v2` (condition **d**) or `models` (condition **e**), the default team `@example/quality` applies. This overrides the assumption that `generated` in tests maps to `@example/sdk-tooling`.  

**Evidence:**  
- Trajectory H20: Path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` has **b** (true) and **c** (true), but **d** (false) and **e** (false). Feedback confirms `@example/sdk-tooling` is incorrect, implying the default `@example/quality` is correct here.  

**Unresolved Alternatives:**  
- Could **condition 3** involve `v2` or `models` to override the default? Not confirmed by this example.  
- Could **condition 2** prioritize `generated` in tests as `@example/quality`? Possible, but no evidence yet.  

**Instance-Specific Guidance:**  
Avoid mapping `generated` in tests to `@example/sdk-tooling` unless `v2` or `models` are explicitly present. Default to `@example/quality` otherwise.
</trajectory_skill>