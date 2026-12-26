<trajectory_skill id="H01">


### Provisional Skill for This Instance

**Observation:**  
If a file path starts with `sdk/src/payments/` (satisfying condition **a**), the team owning the file is **@example/payments**, not **@example/quality**. This is confirmed by the incorrect submission in **H01**, where the path `sdk/src/payments/v1/generated/models/refund.py` was mislabeled as **@example/quality**.

**Key Rule:**  
- **Condition a** (directory after `sdk/src/` is `payments`) maps directly to **@example/payments**.  
- **Condition b** (path starts with `sdk/tests/`) and **Condition c/d/e/f** (generated, v2, models, .py) are irrelevant here.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., generated models in `v1/` might be edge cases).  
- No explicit rule for `v1/` or `generated` directories overriding **condition a**.  

**Future Guidance:**  
Prioritize **condition a** when the path includes `sdk/src/payments/`. Avoid assuming test files (`sdk/tests/`) or generated models (`generated/`) override this unless explicitly stated.  

**Cited Trajectory:**  
- **H01** confirms that `sdk/src/payments/...` → **@example/payments**.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, the correct label was `@example/quality`. This aligns with the rule that **paths starting with `sdk/tests/`** are assigned to `@example/quality`.

**Rule Established:**  
- **Condition 1:** If the path starts with `sdk/tests/` → assign to `@example/quality`.  
  (Supported by trajectory ID: `H02`)

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` in the path, or the `payments` module) were not tested in this case.  
- The default team (`@example/core`) remains untested unless no other conditions apply.

**Instance-Specific Guidance:**  
- Prioritize paths starting with `sdk/tests/` for `@example/quality`.  
- For paths not matching this, check for `generated`, `v2`, or `models` directories to assign to `@example/sdk-tooling`.  
- If the path includes `payments` immediately after `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.  
- Default to `@example/core` if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the path starts with `sdk/tests/` and the filename ends with `.py`, label as `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` (satisfying `b` and `f`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths starting with `sdk/tests/` but not ending in `.py` (e.g., `.js`, `.md`) may fall under different teams (e.g., `@example/quality` or `@example/core`).  
- Paths with `generated`, `v2`, or `models` directories (conditions `c`, `d`, or `e`) might map to `@example/sdk-tooling`, but this requires further validation.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
When a file is in `sdk/src/payments/...` (satisfies **a**) **and** contains a directory named `models` (satisfies **e**) **and** ends with `.py` (satisfies **f**), prioritize **@example/sdk-tooling** over **@example/payments**.  

**Evidence:**  
- Trajectory H04: Path `sdk/src/payments/v1/custom/models/refund.py` satisfies **a**, **e**, and **f**. Submission of `@example/payments` was marked incorrect, implying **@example/sdk-tooling** is the correct label under these conditions.  

**Unresolved Alternatives:**  
- No explicit rule defines the priority of conditions. The observed behavior suggests **(e AND f)** overrides **a** in this case, but this may not generalize without further data.  

**Instance-Specific Guidance:**  
- If **a** is true **and** **(e OR c OR d)** is also true **and** **f** is true, prefer **@example/sdk-tooling**.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for File Path to Team Assignment

**Observation:**  
In trajectory H05, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was correctly labeled as `@example/payments`. The only true fact in this path is **c** ("A directory component is exactly `generated`").

**Rule Induction:**  
If a file path contains the directory component `generated` (fact **c**), assign it to `@example/payments`.

**Supporting Trajectory:**  
- H05: Confirmed that the presence of `generated` in the path maps to `@example/payments`.

**Unresolved Alternatives:**  
- This rule conflicts with the expectation that `generated` might map to `@example/sdk-tooling` (as seen in other examples). However, the feedback confirms `@example/payments` for this case, so the rule is provisionally accepted.  
- No other trajectories are available to test this rule further.  

**Instance-Specific Guidance:**  
For paths containing `generated` at any depth, assign to `@example/payments`. If conflicting evidence arises in future trajectories, re-evaluate the mapping.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the path starts with `sdk/tests/` (condition b), the correct team is **@example/quality**, not **@example/payments**. This is supported by the feedback that the submission of `@example/payments` for a path starting with `sdk/tests/` was incorrect.  

**Unresolved Alternatives:**  
The mapping for condition b (paths starting with `sdk/tests/`) could also potentially map to `@example/sdk-tooling` or `@example/core` if other rules apply, but the feedback rules out `@example/payments` in this case.  

**Example Trajectory ID:** H06
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Path-to-Team Mapping

**Observation**:  
If a file path contains the directory component `v2` **and** ends with `.py`, it is labeled `@example/quality`. This was confirmed by trajectory **H07**, where `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` triggered this rule.

**Supporting Evidence**:  
- The path includes `v2` (satisfies fact **d**).  
- The filename ends with `.py` (satisfies fact **f**).  
- Neither **a** (directory after `sdk/src/` is `payments`) nor **b** (starts with `sdk/tests/`) were true.  
- The third condition, `(c OR d OR e) AND f`, was true due to **d** and **f**, mapping to `@example/quality`.

**Unresolved Alternatives**:  
- Files with `models` (fact **e**) or `generated` (fact **c**) **and** `.py` (fact **f**) may also trigger this condition.  
- No evidence yet confirms whether `@example/sdk-tooling` or `@example/core` would apply in such cases.  

**Instance-Specific Guidance**:  
- Prioritize **d** (presence of `v2`) and **f** (`.py` files) for `@example/quality`.  
- If **a** or **b** are true, they override this rule.  
- Default to `@example/core` if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for File Ownership Determination

**Observation:**  
In trajectory H08, the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled `@example/payments`. This path starts with `sdk/tests/` (condition b is true) and contains directories `v2`, `generated`, and `models` (conditions d, c, and e are true). Despite not satisfying condition a (directory after `sdk/tests/` is not `payments`), the correct label was `@example/payments`.

**Inference:**  
- **Condition b** (path starts with `sdk/tests/`) **AND** **any of c/d/e** (generated, v2, models in the path) → `@example/payments`.  
- This overrides the expectation that `sdk/tests/` might map to `@example/quality` or `@example/sdk-tooling`.  
- **Untested possibilities:** Whether other combinations of conditions (e.g., `b` alone without c/d/e) map to `@example/quality` or `@example/sdk-tooling`.  

**Skill:**  
If a path starts with `sdk/tests/` **and** contains any of the directories `generated`, `v2`, or `models` (at any depth), assign it to `@example/payments`. Otherwise, evaluate other conditions or default to the fallback team.  

**Unresolved Alternatives:**  
- Does `sdk/tests/` without c/d/e map to `@example/quality` or `@example/sdk-tooling`?  
- Is there a hierarchy where `generated/models` directories in `tests` always belong to `@example/payments`?  

**Supporting Trajectory:**  
- H08: Confirmed that `sdk/tests/.../generated/models/...` → `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When a file path starts with `sdk/tests/payments/` (satisfying both **a** and **b**), the team is **@example/payments**, regardless of deeper directories like `generated` or `models`. The presence of `generated` or `models` does not override this primary condition.  

**Evidence:**  
- Trajectory H09: Path `sdk/tests/payments/...` satisfies **a** (immediate `payments` after `sdk/tests/`) and **b** (starts with `sdk/tests/`).  
- Incorrect submission of `@example/sdk-tooling` suggests confusion between test infrastructure (tooling) and module-specific test ownership (payments).  
- Rule **a** takes precedence over **c** or **e** in determining team ownership.  

**Unresolved Alternatives:**  
- Could **generated**/**models** directories imply `@example/sdk-tooling`? No, as **a** and **b** are evaluated first.  
- Could `v1` (not `v2`) affect team assignment? No, **d** is false and not part of the winning condition.  

**Future Guidance:**  
Prioritize **a** and **b** for `sdk/tests/payments/` paths. Treat `generated`/`models` as metadata, not team indicators.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Path Interpretation

**Observations from H10:**
- The path `sdk/tests/payments/v2/generated/models/test_refund.py` starts with `sdk/tests/` (condition **b** is true).
- The directory immediately after `sdk/tests/` is `payments` (condition **a** is also true).
- The filename ends with `.py` (condition **f** is true).

**Key Rule Conflict:**
- Condition **a** (directory `payments` directly under `sdk/src/` or `sdk/tests/`) takes precedence over **b** (paths starting with `sdk/tests/`).
- Since **a** is satisfied, the module is unambiguously `payments`, mapping to `@example/payments`.

**Why H10 Was Incorrect:**
- The submission `@example/core` ignored condition **a** and incorrectly applied a default or unrelated rule.
- Correct label: `@example/payments` (condition **a**).

**Unresolved Alternatives:**
- No evidence yet links `generated`, `v2`, or `models` to `@example/sdk-tooling` or `@example/quality`.
- Future cases with `sdk/tests/` but **no** `payments` directory may default to `@example/core` or another team.

**Instance-Specific Guidance:**
- Prioritize condition **a** (immediate `payments` directory) over **b** (paths starting with `sdk/tests/`).
- Always map `payments` directories under `sdk/src/` or `sdk/tests/` to `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Provisional Rule:**  
If a file path contains both the `generated` and `v2` directories (regardless of depth), the owning team is **`@example/core`**.  

**Observation from H11:**  
The path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` includes `generated` (c) and `v2` (d), which maps to `@example/core`. This confirms the rule for this case.  

**Unresolved Alternatives:**  
- Other combinations of `generated`, `v2`, or `models` (e) might map to different teams (e.g., `@example/sdk-tooling` or `@example/quality`), but no evidence exists to confirm or rule these out.  
- The presence of `payments` (a) or `sdk/tests` (b) alone does not override the `generated`/`v2` rule in this instance.  

**Instance-Specific Guidance:**  
Prioritize `generated` and `v2` in the path over other directory components when determining the team. If both are present, assign to `@example/core`. If only one is present, further analysis (e.g., filename, deeper directory structure) may be required.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Induction:**  
If the path starts with `sdk/src/` and the immediate directory after is `payments`, label `@example/payments`. If the path starts with `sdk/tests/` and contains `v2`, label `@example/quality`. If the path contains `models` and ends with `.py`, label `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H12:**  
- Path starts with `sdk/tests/` (fact **b** is true).  
- Contains `v1` (not `v2`, so fact **d** is false).  
- No `models` (fact **e** is false).  
- Filename ends with `.py` (fact **f** is true).  
- No `generated` (fact **c** is false).  

**Conclusion:**  
None of the three conditions (payments, quality, sdk-tooling) were triggered. The default `@example/core` was applied. This aligns with the rule that files in `sdk/tests/` without `v2`, `models`, or `generated` fall under the default.  

**Unresolved Alternatives:**  
- Could `v1` in the path (not `v2`) affect the `quality` condition?  
- Could other combinations of `generated`, `models`, or `v2` override the default?  
- Is `@example/payments` ever triggered for `sdk/tests/` paths?  

**Instance-Specific Guidance:**  
Focus on the presence of `v2`, `models`, or `generated` in the path. For `sdk/tests/` paths, only `v2` triggers `@example/quality`. `@example/payments` applies only to `sdk/src/payments/` paths.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If a file path contains **generated**, **v2**, and **models** directories (conditions c, d, e), the team is **@example/payments**. This is supported by trajectory **H13**, where the path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfied all three conditions and was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- The rule for `@example/payments` may also apply to other combinations of conditions not tested here.  
- No evidence yet links `@example/sdk-tooling` or `@example/quality` to specific conditions.  

**Instance-Specific Guidance:**  
Prioritize checking for **c AND d AND e** (generated, v2, models) first. If true, assign to `@example/payments`. Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (maps to `@example/payments`). If neither, check if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py` (maps to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Observations from H14:**  
- Path starts with `sdk/tests/` → triggers `@example/quality` (confirmed correct).  
- No `payments` directory or `.py` suffix → rules out other conditions.  

**Unresolved Alternatives:**  
- Could `generated`/`v2`/`models` + `.py` files in `sdk/src/` also map to `@example/sdk-tooling`? Not confirmed by this example.  
- Default behavior (`@example/core`) remains untested here.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill

**Rule:** If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., condition **a** is satisfied), the team is **@example/payments**. This takes precedence over other conditions like **b** (path starts with `sdk/tests/`) or **c/d/e** (generated, v2, models directories).

**Supporting Evidence:**  
- Trajectory **H15**: The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies condition **a** (starts with `sdk/tests/payments`). The submission of `@example/quality` was incorrect, confirming that **a** maps to **@example/payments**.

**Unresolved Alternatives:**  
- It is unclear how conditions **b**, **c/d/e**, or the default map to other labels (e.g., `@example/quality`, `@example/sdk-tooling`, `@example/core`). Further observations are needed to disambiguate these cases.  

**Instance-Specific Guidance:**  
- Prioritize condition **a** (payments directory) over **b** (tests root) or **c/d/e** (generated, v2, models).  
- For paths satisfying **a**, label as **@example/payments** unless additional rules override it.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When a file path starts with `sdk/tests/payments/`, the team is `@example/payments`, not `@example/sdk-tooling`. This is determined by condition **a**, which checks if the directory immediately after `sdk/tests/` is `payments`. The example `H16` confirms this, as the path `sdk/tests/payments/v1/...` satisfies **a** and maps to `@example/payments`, ruling out `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence yet rules out `@example/quality` for paths starting with `sdk/tests/` but not `payments`.  
- No evidence confirms or denies `@example/core` as a fallback for paths outside `sdk/src/` or `sdk/tests/`.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (payments directory under `sdk/src/` or `sdk/tests/`) over other conditions. Use `@example/payments` for paths in `sdk/tests/payments/`, even if they contain `v1`, `custom`, or `codecs`.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Future Cases:**

When the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., **condition a** is true), assign the label `@example/payments`. This overrides other conditions (e.g., `b` or `c/d/e`) because condition a is evaluated first. 

**Example from Trajectory H17:**  
The path `sdk/tests/payments/v2/...` satisfies **condition a** (directory immediately after `sdk/tests/` is `payments`). Despite the presence of `v2` (satisfying **d**) and the test file (satisfying **b**), **a** takes precedence, making `@example/payments` the correct label. The submitted `@example/quality` was incorrect because it prioritized **b** over **a**.

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) but **not a** (e.g., `sdk/tests/other_module/...`), the team might be `@example/quality`.  
- Paths with **c**, **d**, or **e** (e.g., `generated/`, `v2/`, `models/`) and no `payments` directory may map to `@example/sdk-tooling` or `@example/core`, but this requires further examples to confirm.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction:**

- **Observation**: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains `generated` (fact c) and ends with `.py` (fact f), but the label `@example/sdk-tooling` was incorrectly submitted.  
- **Inference**: The presence of `generated` and `.py` does **not** reliably map to `@example/sdk-tooling` in this case. Instead, the correct label likely depends on deeper context (e.g., the file’s role in code generation workflows or its relation to `orders`/`v1`).  
- **Untested Possibility**: Files under `generated` might belong to `@example/core` if they are auto-generated infrastructure code, not tooling.  
- **Evidence Rules Out**: The assumption that `generated + .py` always maps to `@example/sdk-tooling` is invalid.  

**Provisional Skill:**  
If a file is in `sdk/src` and contains `generated` in its path (fact c), default to `@example/core` unless explicitly tied to tooling logic (e.g., `sdk/tooling/` or `sdk/tests/`).  

**Unresolved Alternative:**  
Files in `generated` might still belong to `@example/sdk-tooling` if they directly support SDK generation workflows (e.g., `codegen/` or `schema/` subdirectories). Further examples are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
For paths in `sdk/src` with `generated` and `.py`, prioritize `@example/core` unless the file is explicitly part of SDK generation tooling (e.g., `sdk/tooling/`).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill**: If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments` regardless of other directory components (e.g., `generated`, `models`) or filename extensions. This overrides other conditions like `c`, `d`, `e`, or `f`.  
**Supporting Trajectory**: H19 (path: `sdk/src/payments/v1/generated/models/refund.ts` → correct label: `@example/payments`, not `@example/quality`).  
**Unresolved Alternatives**: While `generated` and `models` might suggest `@example/sdk-tooling` or `@example/core`, the presence of `payments` in the immediate `sdk/src/` or `sdk/tests/` directory takes precedence.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for File Ownership Determination

**Observation:**  
The path `sdk/tests/payments/v2/custom/models/refund.test.ts` was correctly labeled `@example/core`. This path satisfies:  
- **Fact b** (starts with `sdk/tests/`),  
- **Fact d** (`v2` in the path), and  
- **Fact e** (`models` in the path).  

**Rule Established:**  
If a path starts with `sdk/tests/` **and** contains either `v2` or `models` (at any depth), it is assigned to `@example/core`.  

**Unresolved Alternatives:**  
- The presence of `payments` in the path (Fact a) might suggest `@example/payments`, but this was **not** the correct label here. This implies that Fact a is **not** evaluated before the `sdk/tests/` condition in the rule hierarchy.  
- The default label (`@example/quality`) is only used if none of the conditions are met.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` condition with `v2`/`models` over `payments` directory checks. Use `@example/core` for test files in `v2` or `models` subdirectories under `sdk/tests/`.  

**Unconfirmed Possibility:**  
If a path starts with `sdk/src/payments/`, it might still be labeled `@example/payments`, but this requires further testing.
</trajectory_skill>