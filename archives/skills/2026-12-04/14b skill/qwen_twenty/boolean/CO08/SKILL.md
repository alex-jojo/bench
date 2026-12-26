<trajectory_skill id="H01">


**Skill:**  
When a file path includes directories like `v2` or `models` but ends with `.ts` (not `.py`), the third condition `(c OR d OR e) AND f` fails. This triggers the default label, which is **not** `@example/sdk-tooling`. Historical submission H01 incorrectly used `@example/sdk-tooling` for such a case, confirming that the default (likely `@example/core`) applies here.  

**Guidance:**  
- If a file has `v2`/`models` in its path but is not a `.py` file, default to `@example/core` (or another untested label).  
- Avoid assuming `@example/sdk-tooling` unless `f` (`.py`) is true and `c/d/e` is met.  

**Unresolved Alternatives:**  
- The exact default label (e.g., `@example/core` vs. `@example/quality`) is not explicitly confirmed by feedback.  
- Other paths with similar structures may map to different labels depending on untested conditions.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for This Instance

**Observation:**  
When a file path includes the directory `models` (fact `e` is true), and neither the `payments` directory (fact `a`) nor the `sdk/tests/` prefix (fact `b`) is present, the correct label is `@example/sdk-tooling`.  

**Supporting Trajectory:**  
- **H02**: Path `sdk/src/orders/v1/custom/models/dispatch.ts` contains `models` (fact `e`), and neither `payments` (a) nor `sdk/tests/` (b) are present. The label `@example/sdk-tooling` was confirmed as correct.  

**Unresolved Alternatives:**  
- The presence of `models` (e) alone does not definitively rule out other labels (e.g., `@example/core` as a default). Further evidence is needed to confirm whether `models` always maps to `@example/sdk-tooling` or if exceptions exist (e.g., nested `models` in other contexts).  

**Instance-Specific Guidance:**  
- Prioritize `e` (directory `models`) when evaluating paths not matching `a` or `b`.  
- If `e` is true, assign `@example/sdk-tooling` unless additional rules override it.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the file path contains the directory `codecs` at any depth, assign it to `@example/quality`.  

**Observations from H03:**  
- Path: `sdk/src/payments/v1/custom/codecs/refund_codec.ts` includes `codecs` in its directory structure.  
- Despite meeting condition `a` (immediate `payments` directory), the presence of `codecs` overrides the default, leading to `@example/quality`.  

**Unresolved Alternatives:**  
- No other examples confirm whether `codecs` is a universal indicator for `quality` or an isolated case.  
- The role of `v1`/`custom` directories remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize directory components like `codecs` over default assumptions when determining ownership.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Future Cases

**Provisional Rule:**  
If the path contains a directory immediately after `sdk/src/` or `sdk/tests/` named **exactly** `payments`, assign the label `@example/payments`.  

**Supporting Evidence:**  
- Trajectory **H04** confirms this rule: the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` meets the condition (directory after `sdk/tests/` is `payments`), and the label `@example/payments` was correct.  

**Unresolved Alternatives:**  
- The presence of `v1` (condition d) or other subdirectories does not override this rule, as the first-matched condition (a) takes precedence.  
- Other conditions (e.g., `generated`, `models`, or `.py` files) are not tested here and may apply to different cases.  

**Instance-Specific Guidance:**  
Prioritize checking for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`. This is the strongest signal for the `@example/payments` team.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Future Cases

If a file path contains the directory component `generated` **and** ends with `.py`, assign it to **@example/sdk-tooling**.  

**Supporting Evidence**:  
- Trajectory H05: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes `generated` (satisfies **c**) and ends with `.py` (satisfies **f**). The correct label was **@example/sdk-tooling**, confirming this rule.  

**Unresolved Alternatives**:  
- Other combinations of `generated` + non-Python files, or `v2`/`models` directories, may require further testing.  
- No evidence yet links `generated` + `.py` to other teams (e.g., quality or core).  

**Instance-Specific Guidance**:  
Prioritize the **c AND f** condition over others when evaluating paths. If unresolved, default to **@example/sdk-tooling** for generated Python files.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If a path contains a `models` directory or a `generated` directory, label as `@example/quality` (observed in H06). Otherwise, if it starts with `sdk/src/payments/` and ends with `.py`, label as `@example/payments`. If it starts with `sdk/tests/` or contains `v2`, label as `@example/sdk-tooling`. Default to `@example/core`.  

**Evidence:**  
- H06: Path `sdk/src/payments/v1/custom/models/refund.py` contains `models` (fact **e**), triggering `@example/quality` despite `sdk/src/payments/` (fact **a**) and `.py` (fact **f**).  
- Fact **e** takes precedence over **a** and **f** in this instance.  
- Unresolved: Whether `models` alone (without `generated`) always maps to `@example/quality`, or if other conditions might override it in different contexts.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the path starts with `sdk/tests/` **AND** contains any of the directories `generated`, `v2`, or `models`, assign to `@example/core`.  

**Supporting Trajectory:**  
- **H07**: The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies `b` (starts with `sdk/tests/`) and contains `generated`, `v2`, and `models` (facts c, d, e). The correct label was `@example/core`, confirming this rule.  

**Unresolved Alternatives:**  
- It is unclear whether other combinations (e.g., `sdk/src/` with `generated`) map to different teams. This rule applies only to `sdk/tests/` paths with generated/v2/models.  
- The presence of `payments` in the path (fact a) does not override this condition in this case.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Future Cases

**Observation:**  
When a file path includes `generated` and `v2` directories (regardless of depth), and is under `sdk/src/` (not `sdk/tests/`), the correct team is **@example/sdk-tooling**, not @example/quality.  

**Supporting Evidence:**  
- Trajectory H08: Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` includes both `generated` and `v2` (conditions c and d), and is under `sdk/src/` (not `sdk/tests/`). The submission of @example/quality was incorrect, ruling out that label for this pattern.  

**Unresolved Alternatives:**  
- If the file were in `sdk/tests/` (condition b), it might map to @example/quality. However, this case does not meet that condition.  
- The presence of `orders` in the path does not override the `generated`/`v2` pattern for team assignment.  

**Instance-Specific Guidance:**  
For paths containing `generated` or `v2` (at any depth), prioritize **@example/sdk-tooling** over other labels unless explicitly contradicted by other conditions.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` regardless of deeper directories like `v2` or `generated`. These deeper components only trigger `@example/sdk-tooling` if condition **a** is false.  

**Evidence:**  
- Trajectory H09: Path `sdk/src/payments/v2/generated/...` satisfies **a** (immediate `payments` directory after `sdk/src/`), so `@example/payments` is correct. The presence of `generated` and `v2` (conditions **c** and **d**) is irrelevant here because **a** takes precedence.  

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  
- If **a** and **b** are false but **c**, **d**, or **e** are true, assign to `@example/sdk-tooling`.  
- Default to `@example/core` otherwise.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
# Skill for Path-Based Team Assignment

**Observation**:  
For paths starting with `sdk/tests/payments/`, **condition a** is true (directory immediately after `sdk/tests/` is `payments`). This maps to **@example/payments**.  

**Key Rule**:  
- If the path starts with `sdk/tests/payments/`, the file belongs to **@example/payments** (condition a).  
- Other conditions (like `b` for `sdk/tests/` or `c/d/e/f` for generated/v2/models/.py) are irrelevant if condition a is true.  

**Example**:  
- `sdk/tests/payments/v1/custom/models/test_refund.py` → **@example/payments** (not @example/quality).  

**Unresolved Alternative**:  
- If a path starts with `sdk/src/payments/` (not `tests`), does it still map to @example/payments? (Not tested in this trajectory.)  
- What if a path satisfies multiple conditions (e.g., `sdk/tests/payments/models/file.py`)? (Condition a takes precedence.)  

**Default**:  
- If none of the conditions apply, default to **@example/core**.  
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Induction for Path-to-Team Mapping

**Observation from H11:**  
The path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` was correctly labeled `@example/payments`. This path starts with `sdk/tests/` (condition **b**) and contains the directory `generated` (condition **c**). The presence of `generated` and the test context in `sdk/tests/` led to the `@example/payments` label.

**Key Inference:**  
When a path starts with `sdk/tests/` **and** contains a `generated` directory (or other test-related markers like `models`, `v2`, or `.py` files), it is mapped to `@example/payments`. This suggests that **generated/test files in the `sdk/tests/` hierarchy** are owned by the payments team, even if they do not explicitly reference `payments` in their path.

**Provisional Skill:**  
> If a path starts with `sdk/tests/` and includes `generated`, `v2`, `models`, or ends with `.py`, assign it to `@example/payments`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, also assign to `@example/payments`. Otherwise, default to `@example/core` or `@example/sdk-tooling` based on file type (`.py` files may lean toward `@example/sdk-tooling` if not in `sdk/tests/`).

**Unresolved Alternatives:**  
- The rule for `@example/quality` remains undefined in this example.  
- Files in `sdk/src/` with `generated` or `.py` may still require clarification on their team ownership.  
- No evidence yet links `models` or `v2` directories outside `sdk/tests/` to a specific team.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill:**  
If a file path starts with `sdk/tests/` and contains `generated` or `models` directories, assign to `@example/sdk-tooling`.  

**Observations from H12:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Matches:  
  - `sdk/tests/` (Condition b: true)  
  - `generated` (Condition c: true)  
  - `models` (Condition e: true)  

**Reasoning:**  
The submission of `@example/quality` was incorrect. The presence of `generated` and `models` directories (SDK code generation infrastructure) suggests the file is part of **tooling** for SDK development, not quality assurance. Files in `sdk/tests/` with these directories likely belong to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `sdk/tests/` paths with `payments` directories belong to `@example/payments`? Possibly, but `generated/models` implies tooling, not business logic.  
- `@example/core` is a fallback but less likely here.  

**Supporting Trajectory:** H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Path Analysis for Team Assignment

**Observations from H13:**
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` starts with `sdk/tests/` (condition **b** is true).
- The directory immediately after `sdk/tests/` is `payments` (condition **a** is also true).
- The filename ends with `.test.ts`, not `.py` (condition **f** is false).
- The path includes `v2` and `models` directories (conditions **d** and **e** are true, but not relevant here).

**Key Rule:**
- **Condition a** takes precedence over **b**. Since the path is under `sdk/tests/payments/`, the module is `payments`, and the team is **@example/payments**.

**Why the submission was incorrect:**
- The user assumed **@example/sdk-tooling** due to the presence of `v2` and `models`, but these directories do not override the module determined by **a**. The correct team is **@example/payments**.

**Unresolved Alternatives:**
- If a path includes `generated` (condition **c**), it might suggest **@example/core**, but this case does not apply here.

**Guidance:**
- Always prioritize **condition a** (module from `payments` directory) over **b** (tests directory) when both are true.
- Avoid assuming **@example/sdk-tooling** based on `v2`/`models` unless **c** or **f** are explicitly true.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If a file path contains both `v2` and `models` directories at any depth, assign it to `@example/payments`. This is supported by trajectory **H14**, where the path `sdk/src/orders/v2/custom/models/dispatch.py` (containing `v2` and `models`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `generated`, `v2`, or `models` alone) may map to different teams, but no evidence exists in this case.  
- The role of `f` (`.py` files) or `b` (`sdk/tests/` paths) remains untested here.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` **AND** `models` in the path first. If both are present, assign to `@example/payments`. Default to `@example/sdk-tooling` only if none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Future Cases
**When the path starts with `sdk/tests/` (condition b is true), assign the label `@example/quality`, not `@example/core`.**

**Observations from H15:**
- The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies condition **b** (starts with `sdk/tests/`).
- Conditions **d** (contains `v2`) and **e** (contains `models`) are also true, but they are evaluated **after** condition **b**.
- The submitted label `@example/core` was incorrect because **b** (test paths) maps to `@example/quality`, not the default `@example/core`.

**Unresolved Alternative:**  
If a test path contains `generated` (condition **c**) or `payments` (condition **a**), those would override **b**. However, in this case, **b** was the first true condition.

**Supporting Trajectory ID:** H15.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for This Instance

**Observation**:  
If a file path starts with `sdk/tests/` and contains a directory named `models` at any depth, it is owned by `@example/sdk-tooling`. Other test files (without `models`) are owned by `@example/quality`.  

**Supporting Trajectory**:  
- **H16**: Path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` contains `models`, so correct label is `@example/sdk-tooling` (not `@example/quality` as submitted).  

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, or `.py` files might affect the mapping, but these cases are untested here.  
- Files in `sdk/src/` or `sdk/tests/payments/` (matching condition `a`) are explicitly owned by `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize `models` in the path for `@example/sdk-tooling`.  
- Default to `@example/quality` for test files without `models`.  
- Always check for `payments` in `sdk/src/` or `sdk/tests/` first.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This is supported by trajectory H17, where the path `sdk/tests/payments/...` triggered the `a` condition. Other possibilities (e.g., `sdk/tests/` without `payments`, or paths with `generated`, `v2`, or `models` and `.py` files) remain untested in this case but are governed by subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill:**

When the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign `@example/payments`. This overrides other conditions like generated/v2/models (condition **c/d/e**) or test-specific logic (condition **b**). 

**Evidence from Trajectory H18:**  
The path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` satisfies **a** (starts with `sdk/tests/payments`). The incorrect submission of `@example/core` was ruled out, confirming that **a** maps to `@example/payments`. 

**Unresolved Alternatives:**  
- What if a path satisfies **a** and **c/d/e**? The rule still prioritizes **a**.  
- Labels for **c/d/e** or **b** remain unspecified but are distinct from `@example/payments`.  

**Future Guidance:**  
Check for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If true, assign `@example/payments`. Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Path Interpretation**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign `@example/payments`. This takes precedence over other conditions.  

**Evidence from Trajectory H19**:  
- Path: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`  
- Condition **a** is true (directory after `sdk/tests/` is `payments`).  
- Submitted label `@example/core` was incorrect, confirming that **a** maps to `@example/payments`.  

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, and `.py` (conditions **c, d, f**) might suggest other teams, but **a** overrides them.  
- No evidence yet for how `@example/quality` or `@example/sdk-tooling` are triggered.  

**Instance-Specific Guidance**:  
Prioritize condition **a** (payments directory) for ownership. Only evaluate other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
# Skill Induction for File Ownership

**Observation**: When a file path starts with `sdk/src/payments/` and contains a `generated`, `v2`, or `models` directory at any depth (but not ending with `.py`), it maps to `@example/quality`. This overrides the default `@example/payments` assignment for `payments` module files.

**Evidence**:  
- **Trajectory H20** confirms this rule: `sdk/src/payments/v1/generated/codecs/refund_codec.ts` (contains `generated` but ends with `.ts`, not `.py`) → `@example/quality`.

**Unresolved Alternatives**:  
- Files in `sdk/src/payments/` without `generated`, `v2`, or `models` directories (and not in `tests/`) default to `@example/payments`.  
- Files in `sdk/tests/` always map to `@example/quality` (per `b` condition).  
- Files with `generated`, `v2`, or `models` **and** `.py` extensions map to `@example/sdk-tooling`.

**Instance-Specific Guidance**:  
Prioritize checking for `generated`, `v2`, or `models` in paths under `payments` modules, and validate filename extensions to resolve between `@example/quality` and `@example/sdk-tooling`.
```
</trajectory_skill>