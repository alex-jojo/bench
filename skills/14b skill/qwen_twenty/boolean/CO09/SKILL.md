<trajectory_skill id="H01">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign `@example/payments`. This is supported by trajectory **H01**, where the path `sdk/tests/payments/v2/...` satisfied condition **a** (directory after `sdk/tests/` is `payments`) and correctly mapped to `@example/payments`.  

**Unresolved Alternatives:**  
- Condition **b** (path starts with `sdk/tests/`) could also apply here, but **a** takes precedence.  
- Other conditions (e.g., **d** for `v2`) are not tested in this case and may influence other paths.  

**Guidance:**  
Prioritize **a** when the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`, regardless of deeper components like `v2` or `tests`. Use fallback conditions only if **a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill for File Ownership Assignment**  
- **If the path starts with `sdk/tests/`**, assign to `@example/core` (as in H02).  
- **Else if the path is under `sdk/src/payments/` or `sdk/tests/payments/` and ends with `.py`**, assign to `@example/payments`.  
- **Else if any directory component is `generated`, `v2`, or `models`**, assign to `@example/sdk-tooling`.  
- **Default to `@example/quality`**.  

**Evidence**:  
- H02 confirms `sdk/tests/...` maps to `@example/core` (even with `payments` in the path).  
- Unresolved: Whether `@example/payments` applies to `sdk/tests/payments/...` files ending in `.py` (not tested in H02).
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
If a path starts with `sdk/tests/` (Condition b), the correct team is **@example/quality**, not **@example/payments**. This is confirmed by the feedback in **H03**, where the path `sdk/tests/orders/v2/...` triggered Condition b (true) but the submitted label **@example/payments** (Condition a) was ruled out as incorrect.

**Rule:**  
- **Condition b** (path starts with `sdk/tests/`) maps to **@example/quality**.  
- **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) maps to **@example/payments**.  
- **Condition c, d, e, or f** (e.g., `generated`, `v2`, `models`, `.py`) would trigger other labels (e.g., **@example/sdk-tooling**, **@example/core**) if they appear in the path and are evaluated after the first true condition.  

**Unresolved Alternatives:**  
- The exact mapping of Condition c, d, e, or f to labels is not fully established by this example.  
- The default label (**@example/core**) is only used if all conditions (a, b, and others) are false.  

**Example Application:**  
For `sdk/tests/orders/v2/...`, **Condition b** is true → label is **@example/quality**.  
For `sdk/src/payments/...`, **Condition a** is true → label is **@example/payments**.  

**Cited Trajectory:**  
- **H03** confirms that **Condition b** (not a) governs paths starting with `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign to `@example/payments`.  

**Observations:**  
- Trajectory H04 confirms that paths under `sdk/tests/payments/` (e.g., `sdk/tests/payments/v1/...`) satisfy condition **a** (directory after `sdk/tests/` is `payments`) and map to `@example/payments`.  
- Condition **b** (path starts with `sdk/tests/`) is also true here, but **a** takes precedence in the evaluation order.  

**Unresolved Alternatives:**  
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` with deeper nested directories (e.g., `sdk/tests/payments/v2/models/...`) may still satisfy **a** unless overridden by other conditions (e.g., `generated` or `models` directories).  
- No evidence yet rules out paths like `sdk/src/payments/generated/...` from being handled by **a** unless `generated` (condition **c**) or `models` (condition **e**) are explicitly prioritized.  

**Instance-Specific Guidance:**  
Prioritize condition **a** for paths directly under `sdk/src/payments/` or `sdk/tests/payments/`, even if other conditions (like **b**, **c**, or **e**) are also true. Use **a**’s module determination unless a later condition explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Team Assignment

**Observation from Trajectory H05:**  
The path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` contains the directory `v2` (satisfying condition **d**). The submitted label `@example/payments` was incorrect, ruling out condition **a** (which requires `payments` as the immediate directory after `sdk/src/` or `sdk/tests/`). This implies that **paths containing `v2` at any depth are assigned to `@example/sdk-tooling`**.

**Key Rules Established:**  
1. **If any directory component is `v2`** → Assign to `@example/sdk-tooling`.  
2. **If the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`** → Assign to `@example/payments`.  
3. **If any directory component is `models`** → Assign to `@example/core`.  
4. **Default** → Assign to `@example/quality` (if none of the above apply).  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether `models` overrides `v2`) is not tested in this trajectory.  
- No evidence yet confirms whether `generated` (condition **c**) affects team assignment.  

**Instance-Specific Guidance:**  
- Prioritize `v2` → `@example/sdk-tooling` over other conditions.  
- Avoid assuming `payments` ownership unless the immediate post-`sdk/src/` directory is `payments`.  

**Example:**  
- `sdk/src/payments/...` → `@example/payments`  
- `sdk/src/.../v2/...` → `@example/sdk-tooling`  
- `sdk/src/.../models/...` → `@example/core`  
- Default otherwise → `@example/quality`
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Induction

**Observation:**  
Trajectory `H06` confirms that a file in `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is labeled `@example/sdk-tooling`. This path includes the directory `generated` (satisfying **c**) and ends in `.py` (satisfying **f**). The three conditions are evaluated in order, and **c AND f** (condition 3) is the first true match.

**Provisional Skill:**  
If a file path contains **`generated`**, **`v2`**, or **`models`** at any depth **AND** ends with `.py`, assign to **`@example/sdk-tooling`**. Otherwise, check:  
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (**a**) → `@example/payments`.  
2. If the path starts with `sdk/tests/` (**b**) → `@example/quality`.  
3. Default to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet rules out other combinations (e.g., `v2` + `.py` → `@example/sdk-tooling`).  
- No observations confirm or refute whether `models` alone (without `.py`) would trigger condition 3.  

**Instance-Specific Guidance:**  
Prioritize **c OR d OR e** combined with **f** for `@example/sdk-tooling`. Use **a** and **b** only if **c/d/e** and **f** are false.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`.  

**Observations from H07:**  
- The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true).  
- The correct label was `@example/quality`, confirming that **b** maps to this team.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., **c**, **d**, **e**) overriding **b** in other cases.  
- The role of **a** (payments) and **f** (.py files) remains untested in this instance.  

**Future Guidance:**  
Prioritize **b** (paths starting with `sdk/tests/`) for `@example/quality`. For other cases, evaluate **a**, **c**, **d**, **e**, or default to `@example/core` if no conditions match.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/payments/` (condition **a** is true), the team is **@example/payments**, regardless of other directory components like `generated`, `v2`, or `models`. The presence of these directories does not override the module determined by the immediate `payments` directory.  

**Evidence:**  
- Trajectory H08: Path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **a** (immediate `payments` after `sdk/tests/`). Despite `generated`, `v2`, and `models` (conditions **c**, **d**, **e**), the correct label is **@example/payments**, not **@example/quality**.  

**Unresolved Alternatives:**  
- The rules do not explicitly clarify how `generated`, `v2`, or `models` interact with **a**. However, the task definition explicitly states that **a** determines the module **alone**, ignoring later directories.  

**Instance-Specific Guidance:**  
Prioritize **a** (immediate `payments` directory) over other conditions. Labels like `@example/quality` are incorrect for test files in `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Default Label for Non-Matching Paths

**Observation:**  
When the path does not meet condition **a** (directory after `sdk/src/` is `payments`), does not start with `sdk/tests/` (condition **b**), and lacks any directory component of `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) **and** the filename ends with `.py` (condition **f**), the **default label** `@example/core` is used.

**Evidence from Trajectory H09:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- **a** is false (directory is `orders`, not `payments`).  
- **b** is false (starts with `sdk/src/`, not `sdk/tests/`).  
- **c**, **d**, **e** are false (no `generated`, `v2`, or `models` in the path).  
- **f** is true (filename ends with `.py`).  
- Since **a**, **b**, and **(c OR d OR e) AND f** are all false, the **default** `@example/core` applies.  

**Unresolved Alternative:**  
If a path includes `generated`, `v2`, or `models` **and** ends with `.py`, it would trigger `@example/sdk-tooling`. However, this case does not meet that criteria.  

**Future Guidance:**  
For files in `sdk/src/` or `sdk/tests/` that do not match **a** or **b**, and lack `generated`, `v2`, or `models` in their directory structure, use the **default** `@example/core`.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill:  
If a file path contains **`generated`** or **`models`** directories at any depth, assign it to **`@example/sdk-tooling`**. This overrides the default **`@example/core`** unless the path explicitly falls under **`payments`** (condition a) or **`tests`** (condition b).  

### Evidence:  
- **Trajectory H10** shows that `generated/models/` in the path triggered a false submission of `@example/core`. The correct label should be **`@example/sdk-tooling`** due to the presence of `generated` and `models` directories.  
- Conditions c (generated) and e (models) are both satisfied, which aligns with the **sdk-tooling** team.  

### Unresolved Alternatives:  
- No explicit rule yet links `v2` (condition d) to a team, so its impact remains unclear.  
- The exact priority of conditions (e.g., whether `generated` alone suffices) is not fully tested.  

**Future Guidance:** Prioritize `generated` or `models` in the path for **`@example/sdk-tooling`** unless overridden by `payments` or `tests`.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`. This is supported by the observation in **H11**, where a `sdk/tests/` path was incorrectly labeled as `@example/payments`, ruling out that label for such paths. Unresolved alternatives include whether deeper directory components (e.g., `models`) might override this, but no evidence exists to confirm that. Default to `@example/quality` for `sdk/tests/` paths unless contradicted by stronger conditions.  

**Unresolved:**  
Whether `models` (fact **e**) or other facts (e.g., **c**, **d**) could override **b** in this instance. No data confirms or denies this.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Path-to-Team Mapping**  
If a file path starts with `sdk/tests/` and contains a `v2` or `models` directory at any depth, assign it to `@example/quality`. This overrides the default `@example/core` label.  

**Evidence**  
- Trajectory `H12`: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` includes `v2` and `models` under `sdk/tests/`, which was incorrectly labeled `@example/core`. Correct label is `@example/quality`.  

**Unresolved Alternatives**  
- No evidence yet distinguishes between `@example/quality` and `@example/sdk-tooling` for paths with `v2/models` but without `payments`.  
- The role of `generated` directories remains untested in this instance.  

**Instance-Specific Guidance**  
Prioritize `@example/quality` for `sdk/tests/` paths containing `v2` or `models`. Use `@example/core` only when no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign **@example/payments**. This takes precedence over other conditions like `generated`, `v2`, or `models` appearing deeper in the path.  

**Evidence**:  
- Trajectory H13 confirms this rule: `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (correct).  
- Condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is the sole determinant here, overriding other potential matches.  

**Unresolved alternatives**:  
- Could other paths with `generated` or `models` (e.g., `sdk/src/other/generated/models/...`) ever belong to @example/payments? Not ruled out by this example.  
- No evidence yet to distinguish between `sdk/src/payments/...` and `sdk/tests/payments/...` for team assignment.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If a file path starts with `sdk/tests/` **and** contains any of `generated`, `v2`, or `models` directories at any depth, assign to `@example/quality`. This is because the presence of test directories (`sdk/tests/`) combined with code-generation or versioning/modeling components (`generated`, `v2`, `models`) indicates quality assurance work.  

**Example Trajectory Support:**  
- **H14** confirms this rule: `sdk/tests/orders/v1/generated/models/dispatch.test.ts` meets `sdk/tests/` (condition b) and contains `generated`/`models` (conditions c/e), triggering `@example/quality`.  

**Unresolved Alternatives:**  
- What if a file in `sdk/tests/` has none of `generated`, `v2`, or `models`? The default (`@example/core`) would apply, but this scenario hasn’t been observed yet.  
- Files in `sdk/src/` with `payments` (condition a) are explicitly assigned to `@example/payments`, but files in `sdk/src/` without `payments` may default to `@example/core` unless other conditions apply.  

**Future Guidance:**  
Prioritize condition checks in this order:  
1. `a` (payments directory) → `@example/payments`  
2. `b AND (c OR d OR e)` (test + generated/v2/models) → `@example/quality`  
3. `(c OR d OR e) AND f` (generated/v2/models + `.py`) → `@example/sdk-tooling`  
4. Default → `@example/core`
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If a file path contains a directory component named `models` (condition e), assign it to `@example/sdk-tooling`. This is supported by trajectory H15, where the path `sdk/src/orders/v1/custom/models/dispatch.py` included `models` and was incorrectly labeled as `@example/payments`. The correct team for such paths is `@example/sdk-tooling` when conditions a and b are false.  

**Unresolved Alternatives:**  
- The presence of `v2` or `generated` (conditions d/c) could also trigger `@example/sdk-tooling`, but this case only involves `models`.  
- No evidence rules out `@example/core` as a default, but `models` takes precedence here.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the path starts with `sdk/src/payments/` (satisfying condition **a**), assign `@example/payments`. This takes precedence over other conditions like `generated` (c) or `v2` (d), which are irrelevant here.  

**Supporting Evidence:**  
- Trajectory H16: Path `sdk/src/payments/v2/generated/...` triggered condition **a** and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `generated` or `v2`) influencing the label in different contexts.  
- Default labels (e.g., `@example/core`) remain untested in this case.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (payment module in `sdk/src/`) for labeling. Ignore deeper directory components like `v2` or `generated` unless **a** is false.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/`, assign to `@example/sdk-tooling`. This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories).  

**Evidence:**  
- **Trajectory H17** confirms this rule: the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` starts with `sdk/tests/`, and the correct label was `@example/sdk-tooling`.  
- Other conditions (e.g., `generated` and `v2` directories) are present but irrelevant here due to the ordered evaluation of conditions.  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether `generated` or `v2` could override this rule in other cases) is not tested here.  
- No evidence rules out that `sdk/tests/` paths could map to other labels in different contexts.  

**Future Guidance:**  
Prioritize paths starting with `sdk/tests/` for `@example/sdk-tooling`. For other paths, evaluate deeper directory components (e.g., `generated`, `v2`, `models`) in the order of the defined conditions.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill:  
**If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` regardless of deeper directory components (e.g., `v2`, `models`) or the filename ending in `.py`.**  

**Evidence:**  
- Trajectory H18: Path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a** (directory after `sdk/tests/` is `payments`). Despite containing `v2`, `models`, and a `.py` filename (which might suggest `@example/sdk-tooling`), condition **a** takes precedence, ruling out the submitted label `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No explicit rule excludes `@example/core` or `@example/quality` in this case, but condition **a** directly maps to `@example/payments`.  
- The presence of `tests` in the path (condition **b**) is irrelevant here because condition **a** is evaluated first.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other conditions. Deeper components like `v2`, `models`, or `.py` files do not override this rule.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Determining Team Ownership Based on Path Structure

**Observations from Trajectory H19:**
- The file path `sdk/src/orders/v2/custom/models/dispatch.py` contains:
  - `v2` (fact **d**)
  - `models` (fact **e**)
  - Ends with `.py` (fact **f**)
  - Does **not** contain `generated` (fact **c** is false)
  - Is **not** under `payments` (fact **a** is false)
  - Is **not** in `sdk/tests/` (fact **b** is false)

**Key Rule:**
- **Condition 3** requires **all** of `generated`, `v2`, and `models` (facts **c**, **d**, **e**) **and** the file ends with `.py` (fact **f**) to assign `@example/sdk-tooling`.
- Since **c** is false (no `generated`), **Condition 3** fails.
- **Conditions 1** (a) and **2** (b) are also false.
- Thus, the **default** `@example/core` is used.

**Unresolved Alternatives:**
- If `generated` were present (fact **c** true), **Condition 3** would trigger `@example/sdk-tooling`.
- If the file were under `payments` (fact **a** true), it would trigger `@example/payments`.

**Instance-Specific Guidance:**
- For files in `sdk/src/` or `sdk/tests/`:
  - If under `payments`, assign to `@example/payments`.
  - If in `sdk/tests/`, assign to `@example/quality`.
  - If `generated`, `v2`, and `models` are all present **and** the file is `.py`, assign to `@example/sdk-tooling`.
  - Otherwise, default to `@example/core`.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the path starts with `sdk/src/payments/` (satisfying **a**), the team is **@example/payments**, regardless of other conditions like `generated`, `v2`, or `.py` files. This overrides other potential matches (e.g., `@example/quality` or `@example/sdk-tooling`).  

**Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (starts with `sdk/src/payments/`), so the correct label is **@example/payments**. The submission of **@example/quality** was incorrect.  

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) might suggest **@example/sdk-tooling** in other contexts, but **a** takes precedence here.  
- No evidence yet confirms whether **@example/quality** applies to paths starting with `sdk/tests/` (condition **b**).  

**Guidance:**  
Prioritize **a** (paths under `sdk/src/payments/`) for **@example/payments**. Only consider other conditions if **a** is false.
</trajectory_skill>