<trajectory_skill id="H01">


### Provisional Skill

If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to `@example/payments`. This is supported by trajectory **H01**, where the path `sdk/src/payments/v1/generated/models/refund.py` satisfies **a** and the correct label is `@example/payments`, despite the submission of `@example/sdk-tooling`. Other conditions (e.g., presence of `generated`, `models`, or `.py`) are irrelevant if **a** is true. 

**Unresolved alternatives**: The structure of the three ordered conditions and their mapping to labels remains unclear, but **a** takes precedence in this case.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When a file path does not meet condition `a` (immediate `payments` directory after `sdk/src/` or `sdk/tests/`), `b` (starts with `sdk/tests/`), or any of `c`, `d`, or `e` (contains `generated`, `v2`, or `models` at any depth), the default team is **@example/core**.  

**Observations from H02:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- **Condition a**: Fails (immediate directory is `orders`, not `payments`).  
- **Condition b**: Fails (starts with `sdk/src/`).  
- **Conditions c/d/e**: Fails (no `generated`, `v2`, or `models` in path).  
- **Filename**: Ends in `.ts`, not `.py` (condition f irrelevant).  

**Conclusion:**  
The file does not match any of the three conditions, so the **default** applies: **@example/core**. The submission `@example/sdk-tooling` was incorrect because the path lacks `generated`, `models`, or `v2` (which would trigger condition `c`, `e`, or `d`).  

**Unresolved Alternatives:**  
- If `@example/core` is not the default, other labels (e.g., `@example/quality`) might apply, but no evidence rules this out.  
- No historical feedback confirms the default label explicitly.  

**Future Guidance:**  
Default to **@example/core** when none of the conditions `a`, `b`, or `c/d/e` are met.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
# Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/` (condition **b**) map to **@example/quality**, not **@example/sdk-tooling**. The presence of `generated` or `v2` (conditions **c** and **d**) in the path does not override condition **b**. 

**Supporting Evidence**:  
- Trajectory H03: `sdk/tests/orders/v2/generated/...` starts with `sdk/tests/` (condition **b** is true), so the correct team is **@example/quality**, not **@example/sdk-tooling**.  

**Unresolved Alternatives**:  
- If a path starts with `sdk/tests/payments/`, condition **a** would take precedence (maps to **@example/payments**).  
- If none of **a**, **b**, or (**c**/**d**/**e**) are true, default to **@example/core**.  

**Future Guidance**:  
- Prioritize condition **b** (paths starting with `sdk/tests/`) for **@example/quality**.  
- Only use **@example/sdk-tooling** when **c**, **d**, or **e** are true **and** **b** is false.  
```
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, not @example/core. This overrides other potential matches (e.g., `generated`, `models`, or test files).  

**Observations:**  
- The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Condition **b** (path starts with `sdk/tests/`) is also true, but **a** takes precedence in evaluation order.  
- The presence of `generated` and `models` (facts **c** and **e**) does not override **a**.  

**Unresolved Alternatives:**  
- No evidence rules out that other conditions (e.g., `sdk/src/payments/`) might map to the same team.  
- The feedback only confirms that @example/core is incorrect, but does not specify the correct label explicitly.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) over other facts like test files or generated code. Use `@example/payments` for paths matching `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
If a path contains the directory `generated` or `v2` (conditions **c** or **d**), it is assigned to **@example/sdk-tooling**, even if it also falls under `sdk/tests/payments` (conditions **a** and **b**).  

**Supporting Evidence:**  
- Trajectory **H05** had the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`, which satisfies **b** (starts with `sdk/tests/`), **a** (directory after `sdk/tests/` is `payments`), **c** (`generated`), and **d** (`v2`). Despite meeting **a** and **b**, the correct label was **@example/sdk-tooling**, confirming that **c** or **d** takes precedence.  

**Unresolved Alternatives:**  
- It is unclear whether **a** and **b** alone (without **c** or **d**) would map to **@example/payments** or another team. No historical data confirms this.  
- The role of **e** (`models`) or **f** (`.py` files) remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize **c** or **d** when evaluating paths. If either is present, assign to **@example/sdk-tooling**. Otherwise, proceed to evaluate **a** and **b** for `payments`-related files. Default to other teams if none apply.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill

If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`. This is confirmed by the trajectory `H06`, where the path `sdk/tests/payments/v2/...` satisfies condition **a** and maps to `@example/payments`. The incorrect submission of `@example/sdk-tooling` was ruled out by feedback, confirming that **a** takes precedence over other conditions. Unresolved alternatives include whether `v2` or `.py` might influence the label, but these are not part of the first-order rule here.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/src/payments/v2/custom/models/refund.py`, the correct label was `@example/sdk-tooling`. This path satisfies:  
- **a**: `sdk/src/payments/` is present.  
- **d**: `v2` is a directory component.  
- **e**: `models` is a directory component.  
- **f**: Filename ends with `.py`.  

**Condition Logic (tested):**  
1. **If `a` AND `b`** (i.e., `sdk/src/payments/` **and** path starts with `sdk/tests/`) → `@example/payments`.  
2. **If `c` OR `d`** (i.e., `generated` or `v2` in any directory) → `@example/sdk-tooling`.  
3. **If `e` AND `f`** (i.e., `models` in any directory **and** `.py` filename) → `@example/quality`.  
4. **Default**: `@example/core`.  

**Key Inference:**  
- The presence of **`v2`** (d) in the path **overrides** the `payments` module (a) and triggers the `@example/sdk-tooling` label.  
- This suggests that **`v2`** and **`generated`** (c) are strong indicators of `sdk-tooling` ownership, even if the path is nested under `payments`.  

**Unresolved Alternatives:**  
- Could **`models`** (e) alone (without `v2` or `generated`) map to `@example/quality`? The example does not test this scenario.  
- What if a path has both `v2` (d) and `models` (e)? The first true condition (d) would still apply, but this needs validation.  

**Future Guidance:**  
- Prioritize `c` (generated) or `d` (v2) in the path to assign to `@example/sdk-tooling`.  
- Reserve `@example/payments` for paths under `sdk/src/payments/` **without** `v2` or `generated`.  
- Use `@example/quality` only when `models` and `.py` are present **and** no higher-priority conditions are met.  

**Supporting Trajectory ID:** H07.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
# Skill for Path Labeling

**Observation**: The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled `@example/core`. This path starts with `sdk/tests/` (condition **b**), but the label is **core** (the default), indicating that **b** does not directly map to **core** in this instance. Instead, the absence of **a** (directory after `sdk/tests/` is not `payments`) and the presence of **d**, **e**, and **f** (directory components `v1`, `models` and filename ending in `.py`) suggest that **core** is the fallback for test-related files not explicitly tied to `payments`.

**Provisional Rule**:  
If the path starts with `sdk/tests/` **and** the immediate directory after `sdk/tests/` is not `payments`, the label defaults to `@example/core`. This aligns with the example where `sdk/tests/orders/...` falls under **core** despite containing test files.

**Unresolved Alternatives**:  
- It is unclear if conditions involving `generated` (**c**) or other combinations (e.g., `models` + `.py`) override this rule.  
- The role of `v1` (**d**) and `models` (**e**) in labeling remains untested in this example.  

**Instance-Specific Guidance**:  
Prioritize `@example/core` for test files in `sdk/tests/` unless explicitly tied to `payments` (via **a**) or other conditions (e.g., `generated` files).  
```
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Induction for Path Labeling

**Observations from H09:**
- **Path:** `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`
- **Facts matched:**  
  - `b` (starts with `sdk/tests/`) ✅  
  - `c` (contains `generated`) ✅  
  - `d` (contains `v2`) ✅  
  - `f` (filename ends with `.py`) ✅  
- **Correct label:** `@example/payments`  

**Provisional Rule:**  
If the path **starts with `sdk/tests/`** **and** contains the directory `generated` (fact `c`), the label is `@example/payments`. This overrides the default and other conditions.  

**Key Inference:**  
The combination of `b` (test suite) and `c` (generated code) strongly correlates with `@example/payments` ownership, even if the directory after `sdk/tests/` is not `payments` (fact `a` is false). This suggests that `@example/payments` owns test files in `generated` directories under `sdk/tests/`.  

**Unresolved Alternatives:**  
- Could `@example/quality` own files with `generated` and `v2` (facts `c` and `d`)?  
- Does `@example/sdk-tooling` apply to files ending with `.py` (fact `f`) in `generated`?  

**Instance-Specific Guidance:**  
Prioritize the rule:  
`@example/payments` if `b` (test suite) **and** `c` (generated) are true.  
Otherwise, evaluate other conditions or use the default.  

**Example:**  
For `sdk/tests/models/generated/file.py`, `@example/payments` applies due to `b` and `c`.  
For `sdk/src/payments/file.py`, `@example/payments` applies due to `a`.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to `@example/payments`. This overrides other conditions like starting with `sdk/tests/` (condition **b**) or containing `generated`, `v2`, or `models` (conditions **c**, **d**, **e**).  

**Observation from H10:**  
The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition **a** (directory after `sdk/tests/` is `payments`). The incorrect submission of `@example/quality` was ruled out, confirming that **a** takes precedence over **b** (which might otherwise map to `@example/quality`).  

**Unresolved Alternatives:**  
- Could `generated`, `v2`, or `models` in the path override condition **a**? Not in this case, as **a** is evaluated first.  
- Are there exceptions where **a** does not apply even if `payments` is present? Unconfirmed; requires further examples.  

**Future Guidance:**  
Prioritize condition **a** (directory structure) over path prefixes or nested directories. Use `@example/payments` for files under `sdk/src/payments/` or `sdk/tests/payments/`, regardless of deeper components like `v2` or `generated`.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Induction for Path-to-Team Mapping**  
When a file path contains **any directory component matching `generated`**, `v2`, or `models` (regardless of depth), it is assigned to **`@example/sdk-tooling`**, even if it also falls under `sdk/src/payments/`. This overrides the `payments` module rule (condition a).  

**Supporting Evidence**:  
- Trajectory **H11** shows that `sdk/src/payments/v2/generated/...` (matching `v2` and `generated`) was incorrectly labeled `@example/payments`. The correct label is `@example/sdk-tooling` due to the presence of `generated` and `v2`.  

**Unresolved Alternatives**:  
- Could `generated`/`v2` directories in `sdk/tests/` also map to `@example/sdk-tooling`? Not yet confirmed.  
- Does `models` alone (without `generated`/`v2`) trigger `@example/sdk-tooling`? Possibly, but requires further testing.  

**Instance-Specific Guidance**:  
Prioritize checking for `generated`, `v2`, or `models` in the path before evaluating `payments` or `tests` directories.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If a file path contains a directory component `models` (fact `e`) but the filename does not end with `.py` (fact `f` is false), and none of the higher-priority conditions (e.g., `a`, `b`, or `c`/`d`/`e` combined with `f`) are met, then the default label `@example/core` is applied.  

**Observations from H12:**  
- Path `sdk/src/orders/v1/custom/models/dispatch.ts` includes `models` (satisfies `e`), but the filename ends in `.ts` (negates `f`).  
- No other conditions (`a`, `b`, or `c`/`d`/`e` combined with `f`) were triggered, so the default `@example/core` was used.  

**Unresolved Alternatives:**  
- The exact conditions for `@example/sdk-tooling` or `@example/quality` are not yet confirmed.  
- The role of `v2` (fact `d`) or `generated` (fact `c`) in combination with other facts remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking for `a` (payments directory), then `b` (tests path), and finally evaluate `c`, `d`, or `e` **only if** the filename is `.py` (fact `f`). If none apply, default to `@example/core`.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill Induction for Instance H13**  
**Observation:** The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (fact **b** is true) and contains directories `generated` (fact **c**), `v2` (fact **d**), and `models` (fact **e**). The filename ends in `.ts`, so fact **f** is false.  

**Inferred Rule:**  
If **b** is true **and** (**c** OR **d** OR **e**) is true, the correct label is **@example/sdk-tooling** (not **@example/core** as submitted).  

**Evidence:**  
- The submission of **@example/core** was marked incorrect for this path.  
- The presence of `generated`, `v2`, and `models` in a test directory strongly correlates with SDK tooling infrastructure (e.g., generated test code for API models).  

**Unresolved Alternatives:**  
- Could **@example/quality** be valid? Unlikely, as quality teams typically handle validation logic, not generated test scaffolding.  
- Could **@example/payments** be valid? No, as the path does not contain `payments` (fact **a** is false).  

**Instance-Specific Guidance:**  
For paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models`, prioritize **@example/sdk-tooling**. Avoid **@example/core** unless the file is a core SDK implementation (not tests or generated code).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill

**Observation:** When a file path contains any directory component named `generated`, `v2`, or `models` **and** ends with `.py`, the label is `@example/sdk-tooling`. This overrides other conditions like `payments` or `tests` directories.  

**Supporting Trajectory ID:** H14  
- Path: `sdk/src/payments/v1/custom/models/refund.py`  
  - Contains `models` (satisfies `e`) and ends with `.py` (satisfies `f`).  
  - Condition 1 (`(c OR d OR e) AND f`) is true, so `@example/sdk-tooling` is assigned.  

**Unresolved Alternatives:**  
- If a path satisfies `a` (e.g., `sdk/src/payments/...`) **without** `c`, `d`, or `e`, the fallback would be `@example/payments`.  
- Paths starting with `sdk/tests/` (satisfying `b`) would map to `@example/quality` unless overridden by `c`, `d`, or `e` + `.py`.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory **and** `.py` extension first. Only if these fail, evaluate `a` or `b`.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill

**If the path starts with `sdk/tests/` and contains any directory named `generated`, `v2`, or `models` at any depth, label it `@example/core`.**

**Supporting Evidence:**
- Trajectory ID `H15`: The path `sdk/tests/orders/v2/custom/models/dispatch.test.ts` starts with `sdk/tests/` and contains both `v2` and `models` directories. The correct label was `@example/core`.

**Unresolved Alternatives:**
- It is unclear whether paths in `sdk/tests/` without `generated`, `v2`, or `models` (e.g., `sdk/tests/orders/order.test.ts`) should be labeled `@example/quality` or another team. This example does not test that scenario.

**Instance-Specific Guidance:**
- Prioritize checking for `generated`, `v2`, or `models` in the path when evaluating `sdk/tests/` paths. If any of these directories are present, assign `@example/core`.
</trajectory_skill>

<trajectory_skill id="H16">


```markdown
### Skill for File Ownership Assignment

**Observations from H16:**
- Path: `sdk/tests/orders/v1/generated/models/dispatch.test.ts`
- Submitted: `@example/quality` (correct)

**Rule Derivation:**
1. **Condition 1 (Payments Team):**  
   If the path starts with `sdk/src/` or `sdk/tests/` **and** the next directory is `payments`, assign to `@example/payments`.  
   *Evidence:* Not applicable here (next directory is `orders`, not `payments`).

2. **Condition 2 (Quality Team):**  
   If the path starts with `sdk/tests/` **and** contains `generated`, `v2`, or `models` in any directory, assign to `@example/quality`.  
   *Evidence:* Path starts with `sdk/tests/` (✓), and includes `generated` and `models` (✓). Matches H16's correct label.

3. **Condition 3 (SDK Tooling Team):**  
   If the file ends with `.py` **and** contains `generated`, `v2`, or `models` in any directory, assign to `@example/sdk-tooling`.  
   *Evidence:* File ends with `.test.ts` (✗), so this condition is not triggered.

**Default (Core Team):**  
Used if none of the above conditions apply.

**Unresolved Alternatives:**  
- Could `generated`/`models` in `sdk/src/` (not `tests/`) map to `@example/sdk-tooling`?  
  *Unconfirmed:* No explicit examples in feedback.  
- Could `.test.ts` files in `sdk/tests/` without `generated`/`models` map to `@example/core`?  
  *Unconfirmed:* No feedback to rule this out.

**Instance-Specific Guidance:**  
Prioritize `@example/quality` for `sdk/tests/` paths with `generated`/`models`/`v2`. Use `@example/sdk-tooling` only for `.py` files with those directories. Default to `@example/core` otherwise.
```
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Path Ownership Determination for SDK Modules

**Observations from Trajectory H17:**
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`
- Condition **a** is satisfied: The directory immediately after `sdk/tests/` is `payments`.
- Conditions **c** (generated) and **e** (models) are also true but occur **after** the `payments` directory in the path hierarchy.
- The filename does **not** end in `.py` (condition **f** is false).

**Key Rule Application:**
- **Condition a** takes precedence over other conditions (including **b**, **c**, **d**, **e**) because it directly identifies the module (`payments`) from the directory structure.
- Even though **c** and **e** are true, they are **not** the first-matching condition in the evaluation order.

**Correct Label:**  
`@example/payments` (not `@example/core` as submitted).

**Unresolved Alternatives:**  
- No evidence yet confirms whether generated/models directories in `sdk/tests/payments/` should override module ownership.  
- Further examples are needed to validate if **c**/**e** can ever override **a** in nested paths.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** (explicit `payments` directory after `sdk/src/` or `sdk/tests/`) to determine module ownership. Use **c**, **d**, or **e** only if **a** is not satisfied.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If a path contains any `generated`, `v2`, or `models` directory at any depth, assign to `@example/core`. Otherwise, if the path starts with `sdk/tests/`, assign to `@example/quality`. If the filename ends with `.py`, assign to `@example/sdk-tooling`. Default to `@example/payments`.  

**Observation Support:**  
- Trajectory H18 confirms that paths with `generated` and `v2` (e.g., `sdk/src/orders/v2/generated/...`) map to `@example/core` (correct feedback).  
- Unresolved alternatives: The presence of `.py` (condition f) is not tested here, but the order of conditions implies it is evaluated after `generated`, `v2`, or `models`.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Path-to-Team Mapping

**Observations from Trajectory H19:**  
- Paths starting with `sdk/tests/` and containing `v2` or `models` directories are assigned to `@example/sdk-tooling`.  
- The presence of `payments` as the immediate subdirectory of `sdk/tests/` (satisfying **a**) does not override this rule.  
- Conditions involving `generated` (**c**) or `.py` files (**f**) are untested in this case.  

**Instance-Specific Guidance:**  
- Prioritize **Condition 1**: `b AND (d OR e)` → `@example/sdk-tooling` (as in H19).  
- If **a** is true but **d OR e** is false, fall back to `@example/payments`.  
- **c** and **f** remain untested; their conditions (e.g., `generated` or `.py`) may map to other teams but require further validation.  

**Unresolved Alternatives:**  
- It is unclear whether `@example/core` or `@example/quality` would apply if **c** or **f** were true.  
- The interaction between **a** and **d/e** (e.g., `sdk/src/payments/v2/...`) is not tested here.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the path starts with `sdk/src/` and contains no `payments`, `generated`, `v2`, or `models` directories, and the filename ends with `.py`, the team is **@example/core** unless another condition applies. This is supported by trajectory H20, where the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` (no `payments`, `generated`, `v2`, or `models`) was incorrectly labeled as `@example/sdk-tooling`. The correct label here is likely `@example/core` by default, as the path does not meet any other team-specific conditions.  

**Unresolved alternatives:**  
- Could `codecs` imply `@example/sdk-tooling`? Possibly, but the feedback rules this out.  
- Is there a hidden rule for `orders`? Not confirmed by evidence.  

**Guidance:**  
Default to `@example/core` for `sdk/src/` paths lacking `payments`, `generated`, `v2`, or `models`, unless a stricter condition (e.g., `tests/`, `payments/`, or `models/`) explicitly applies.
</trajectory_skill>