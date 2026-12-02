<trajectory_skill id="H01">


### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments` regardless of other directory components like `generated`, `models`, or `v2`.**  

**Supporting Trajectory ID:** H01  
- The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition **a** (immediate directory after `sdk/src/` is `payments`).  
- Even though the path includes `generated` (c) and `models` (e), **condition a takes precedence** in the ordered evaluation.  
- The incorrect submission of `@example/quality` highlights that deeper directories or file types (e.g., `.py`) do not override condition a.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` directories in non-`payments` paths (e.g., `sdk/src/core/models/`) would map to a different team.  
- The role of `v2` (d) or `tests` (b) in other contexts remains untested.  

**Future Guidance:**  
- Prioritize **condition a** (payment module) when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`.  
- Only evaluate other conditions (e.g., `generated`, `models`) if condition a is **not** met.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Path-to-Team Mapping

**Observation**: When a file path starts with `sdk/tests/`, it is assigned to `@example/quality`.  

**Evidence**:  
- Trajectory H02: Path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, and the correct label was `@example/quality`.  
- No other conditions (e.g., `generated`, `v2`, `models`, or `payments`) were triggered in this case.  

**Rule**:  
If a path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  

**Unresolved Alternatives**:  
- Could paths in `sdk/tests/` with nested `payments` directories (e.g., `sdk/tests/payments/...`) override this rule? (Not tested in this example.)  
- Does the presence of `.py` (condition **f**) or other markers (e.g., `generated`, `models`) affect this mapping? (No evidence in this case.)  

**Future Guidance**:  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. If conflicting conditions arise, evaluate their order of precedence.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for This Instance

**Observation:**  
In the example (H03), the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled as `@example/payments`. Despite the path starting with `sdk/tests/` (which might suggest a different team), the presence of the `models` directory component (condition e) and the filename ending in `.py` (condition f) contributed to the label. However, the key factor was the **`models` directory** in the path, which aligns with the team responsible for payment-related models.

**Skill:**  
If the path contains a `models` directory component **and** starts with `sdk/tests/`, the team is `@example/payments`. This overrides the default behavior for test files and aligns with the business logic of payment model testing.

**Evidence:**  
- Trajectory H03 confirms this rule: `models` in the path + `sdk/tests/` prefix → `@example/payments`.  
- Alternative explanations (e.g., filename ending in `.py` or `v2` directory) are unresolved but not contradicted by this single observation.

**Unresolved Alternatives:**  
- Could the presence of `models` alone (without `sdk/tests/`) also map to `@example/payments`?  
- Does `sdk/tests/` with a different directory (e.g., `v1`) map to a different team?  

This rule should be tested with additional trajectories to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for File Ownership Determination

**Observations from Example H04:**
- The path `sdk/src/payments/v1/custom/models/refund.py` includes:
  - A `models` directory (satisfies **e**).
  - A `.py` filename (satisfies **f**).
  - The directory after `sdk/src/` is `payments` (satisfies **a**).
- The submitted label `@example/payments` was **incorrect**, indicating that **e AND f** took precedence over **a** in the condition hierarchy.

**Derived Rule:**
If a file's path contains a `models` directory component **and** ends with `.py`, it is owned by the **quality** team (`@example/quality`), regardless of its position under `sdk/src/payments`.

**Unresolved Alternatives:**
- The example does not confirm whether `@example/sdk-tooling` or `@example/core` would apply in cases where **e AND f** are false but **a** is true.
- The exact ordering of conditions (e.g., whether **e AND f** overrides **a**) is inferred from the feedback, but further examples are needed to confirm this rule universally.

**Instance-Specific Guidance:**
- Prioritize **e AND f** (models + .py) for quality team ownership.
- Use **a** (sdk/src/payments) as a fallback if **e AND f** are not met.
- Default to `@example/sdk-tooling` or `@example/core` only if neither **a** nor **e AND f** apply.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for This Instance**  
If a path contains a directory component exactly named `generated` (fact **c**), assign the label `@example/payments`. This is supported by trajectory **H05**, where the path included `generated` and the correct label was `@example/payments`.  

**Unresolved Alternatives**  
- Other conditions (e.g., `a`, `b`, or combinations of `d`, `e`, `f`) could also map to `@example/payments` in other cases, but no evidence rules this out.  
- The presence of `generated` alone does not definitively establish a permanent rule (as per feedback semantics), but it is the only observed trigger for `@example/payments` in this instance.  

**Instance-Specific Guidance**  
Prioritize fact **c** (directory `generated`) as the primary determinant for `@example/payments`, but remain open to alternative mappings if additional examples emerge.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**) and contains a directory component of `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign `@example/sdk-tooling`.  

**Observations from trajectory H06:**  
- Path starts with `sdk/tests/` (condition **b** is true).  
- Contains `generated` and `v2` (conditions **c** and **d** are true).  
- The submitted label `@example/payments` was incorrect, confirming that **b** alone is insufficient to assign **payments**.  

**Unresolved alternatives:**  
- The exact mapping of conditions to labels is not fully specified, but **b** combined with **c/d/e** likely maps to **sdk-tooling**.  
- Other conditions (e.g., **a**, **f**) may override this in different contexts.  

**Future guidance:**  
Prioritize `@example/sdk-tooling` for paths under `sdk/tests/` with `generated`, `v2`, or `models`. Use `@example/payments` only when the directory after `sdk/src/` or `sdk/tests/` is **exactly** `payments` (condition **a**).
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Future Cases:**  
If a file is in `sdk/src/` and contains a `v2` directory component **and** ends with `.py`, assign to `@example/quality`. This is supported by trajectory **H07**, where the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` met these criteria and was correctly labeled as quality.  

**Unresolved Alternatives:**  
- Files in `sdk/src/` with `v2` but not `.py` (e.g., `.json`) may fall under a different team.  
- Files in `sdk/tests/` with `v2` and `.py` could also be quality, but this requires further validation.  
- The presence of `generated` or `models` directories (conditions c or e) might override this rule, but no such cases are observed here.  

**Instance-Specific Guidance:**  
Prioritize `v2` + `.py` in `sdk/src/` for `@example/quality`. Default to `@example/core` if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for File Ownership Assignment

**Observation:**  
When a file path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models` at any depth, it is assigned to `@example/payments`. This pattern was validated by **trajectory H08**, where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` satisfied this condition and was correctly labeled as `@example/payments`.

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains any of the directory components `generated`, `v2`, or `models` (at any depth), assign to `@example/payments`. This overrides other conditions like `a` (direct `payments` directory) or `f` (`.py` files). If none of these apply, default to `@example/core`.

**Unresolved Alternatives:**  
- The rationale for prioritizing `sdk/tests/` paths with `generated`, `v2`, or `models` over `a` (direct `payments` directory) is unclear. This may reflect a policy where test files in specific subdirectories are grouped under `payments` regardless of their immediate parent.  
- The exclusion of `@example/quality` and `@example/sdk-tooling` in this case suggests these labels are reserved for other patterns not observed here.  

**Example Guidance:**  
For paths like `sdk/tests/anything/v2/models/file.ts`, assign to `@example/payments`. For paths like `sdk/src/payments/file.py`, use `a` to assign to `@example/payments`. For `.py` files not in `sdk/tests/`, use `f` for `@example/sdk-tooling`. Default to `@example/core` otherwise.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign to `@example/payments`. This overrides other conditions like **b** (tests) or **c** (generated). The example path (`sdk/tests/payments/...`) satisfies **a**, so the correct label is `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could **b** (tests) and **c** (generated) imply `@example/sdk-tooling` in some cases? Not confirmed; **a** takes precedence.  
- The presence of `generated` and `models` (conditions **c** and **e**) might suggest `@example/quality` in other contexts, but **a** is evaluated first.  

**Guidance:**  
Prioritize condition **a** (payments directory) over **b** (tests) or **c** (generated). Use `@example/payments` for paths under `sdk/src/payments` or `sdk/tests/payments`.  

**Supporting Trajectory ID:** H09 (incorrect submission: `@example/sdk-tooling` for a path satisfying **a**).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill:  
**When a file path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` in its directory structure, it belongs to `@example/sdk-tooling`.**

**Evidence:**  
- Trajectory H10: Path `sdk/tests/payments/v2/generated/models/test_refund.py` includes `sdk/tests/` (condition b) and contains `generated`, `v2`, and `models` (conditions c, d, e). The correct label is **not** `@example/core`, ruling out submissions that prioritize the `.py` extension (condition f) without checking higher-order conditions.  
- The presence of `payments` in the directory structure (condition a) does not override this, as the path is in `sdk/tests/` (not `sdk/src/`), and the `generated`/`v2`/`models` directories indicate tooling infrastructure rather than business logic.  

**Unresolved Alternatives:**  
- Could `@example/quality` apply if the file is strictly a test? No, because the presence of `generated`/`v2`/`models` points to SDK tooling, not quality assurance.  
- Could `@example/payments` apply? No, as the file is in `sdk/tests/`, not `sdk/src/payments/`.  

**Future Guidance:**  
- Always evaluate condition b (path starts with `sdk/tests/`) **before** checking `.py` (condition f).  
- Prioritize directories like `generated`, `v2`, or `models` over filename extensions when determining ownership.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill:  
**If the path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` in its directory structure, label `@example/core`. Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, label `@example/payments`. If the filename ends with `.py`, label `@example/sdk-tooling`. Default to `@example/quality`.**

**Observations from H11**:  
- The path `sdk/tests/payments/v2/generated/...` satisfies `b` (starts with `sdk/tests/`) and `c`/`d` (contains `generated` and `v2`).  
- This confirms the rule: `b AND (c OR d OR e)` → `@example/core`.  

**Unresolved Alternatives**:  
- Paths that satisfy both `a` (e.g., `sdk/src/payments/...`) and `b` with `c/d/e` would still prioritize `b` due to evaluation order.  
- The role of `f` (`.py` files) and the default (`@example/quality`) remains untested in this example.  

**Instance-Specific Guidance**:  
- Focus on the presence of `generated`, `v2`, or `models` in `sdk/tests/` paths for `@example/core`.  
- Verify if `a` or `f` conditions override this in other cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for File Ownership in This Instance

**Observations from Trajectory H12:**  
- The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/` (fact **b** is true).  
- The filename ends with `.py` (fact **f** is true).  
- The correct label was `@example/core`.  

**Rule Derived:**  
If a file's path starts with `sdk/tests/` (fact **b**) **and** the filename ends with `.py` (fact **f**), then the file is owned by `@example/core`.  

**Unresolved Alternatives:**  
- The presence of `payments` in the path (fact **a**) does not override this rule in this case, suggesting that `sdk/tests/` files are prioritized for `@example/core` regardless of subdirectories.  
- No evidence yet confirms whether `@example/core` applies to all `sdk/tests/` files or only those with `.py` extensions.  

**Instance-Specific Guidance:**  
- Files in `sdk/tests/` with `.py` filenames are assigned to `@example/core`.  
- Other combinations (e.g., `sdk/src/`, `generated/`, `v2/`, `models/`) require further observations to clarify their mappings.  

**Supporting Trajectory ID:** H12.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Future Cases in This Instance**  
If the path contains any of the directories `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the team is **@example/payments**. This is supported by **trajectory H13**, where the path `sdk/src/orders/v2/generated/models/dispatch.ts` met all three conditions and was correctly labeled `@example/payments`.  

**Unresolved Alternatives**  
- The presence of `v2` or `models` might also map to other teams (e.g., `@example/core` or `@example/sdk-tooling`) in other cases, but this example rules out those options for this instance.  
- The exact ordering of conditions (e.g., whether **c**, **d**, **e** are grouped together) remains unclear but is consistent with this trajectory.  

**Instance-Specific Guidance**  
Prioritize paths containing `generated`, `v2`, or `models` as **@example/payments** unless overridden by a higher-priority condition (e.g., `a` or `b`).
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases

If the path starts with `sdk/tests/`, assign `@example/quality` regardless of other directory components or filename extensions. This overrides other conditions like `v2` or `generated` directories.

**Supporting Trajectory ID**: H14  
**Unresolved Alternatives**: Paths under `sdk/src/` with `payments` directories might still require further checks, but this rule is confirmed for `sdk/tests/` paths.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to **@example/payments**. This overrides other factors like `generated`, `v1`, or test files.  

**Supporting Trajectory:**  
- **H15** confirms that `sdk/tests/payments/...` triggers condition **a** (directory after `sdk/tests/` is `payments`), mapping to **@example/payments**, not **@example/quality**.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated` or `v1` directories) overriding **a** in edge cases. Further data needed to confirm **a** is strictly prioritized.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over other path components like `generated`, `v1`, or test file extensions.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill:  
**When the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.**  

**Observations from H16**:  
- The path `sdk/tests/payments/v1/...` satisfies **condition a** (directory after `sdk/tests/` is `payments`).  
- The submitted label `@example/sdk-tooling` was incorrect, confirming that **condition a** maps to `@example/payments`, not tooling.  
- **Unresolved**: Whether `@example/quality` or `@example/core` might apply in edge cases (e.g., files in `sdk/tests/` but not under `payments`).  

**Future Guidance**:  
- Prioritize **condition a** (payments module) over other conditions.  
- Avoid assuming test files (`*.test.ts`) automatically belong to `@example/quality` unless explicitly ruled by other conditions.  

**Alternative Possibilities**:  
- If a file is in `sdk/tests/` but **not** under `payments`, it might belong to `@example/quality` (untested in this example).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Path Ownership Determination for SDK Modules

**Observations from Trajectory H17:**
- Path: `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`
- Submitted label: `@example/quality` (incorrect)
- Correct label: `@example/payments`

**Key Rules Applied:**
1. **Condition a** (highest priority): The path starts with `sdk/tests/payments/`, so the module is **payments**. This overrides other conditions like the presence of `v2` or test files.
2. **Condition b** (path starts with `sdk/tests/`) is also true, but it is **not prioritized** over condition a.
3. **Condition d** (presence of `v2`) and **condition f** (file ends with `.test.ts`) are irrelevant here because condition a is the first true condition.

**Unresolved Alternatives:**
- If the path had **not** started with `sdk/tests/payments/` (e.g., `sdk/src/other_module/v2/...`), the team would depend on other conditions (e.g., `v2` might map to `@example/sdk-tooling`).
- The presence of `v2` in this case is a **red herring** and does not override the `payments` module determination.

**Instance-Specific Guidance:**
- Always prioritize **condition a** when the path begins with `sdk/src/payments/` or `sdk/tests/payments/`. The filename, nested directories, or test markers (like `.test.ts`) do **not** override this.
- If the path does **not** satisfy condition a, evaluate `v2` or `models` directories for `@example/sdk-tooling`, and `.py` files for `@example/core`. Default to `@example/quality` only if none apply.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Path-Based Team Assignment

**Observation:**  
In trajectory **H18**, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes the directory component `generated` and ends with `.py`. The submitted label `@example/sdk-tooling` was marked **incorrect**, implying the correct team is **not** `@example/sdk-tooling`.

**Inference:**  
- **Condition 3** (presence of `generated`, `v2`, or `models` **and** `.py` file) likely maps to **`@example/core`**, not `@example/sdk-tooling`.  
- The presence of `generated` (a synthetic code generation directory) and `.py` (a Python file) suggests the file is auto-generated tooling, which aligns with **core infrastructure** rather than SDK-specific tooling.

**Guidance for Future Cases:**  
If a file path contains **`generated`** (at any depth) **and** ends with **`.py`**, assign it to **`@example/core`**. This overrides other conditions (e.g., `sdk/src/` or `sdk/tests/` prefixes) in this instance.

**Unresolved Alternatives:**  
- No evidence rules out that `generated` files in `sdk/tests/` might map to `@example/quality` (e.g., test scaffolding).  
- Further feedback is needed to confirm whether `v2` or `models` directories with `.py` files also map to `@example/core`.  

**Example:**  
- `sdk/src/payments/models/user.py` → `@example/payments` (condition a).  
- `sdk/tests/generated/api.py` → `@example/core` (condition c + f).  
- `sdk/src/v2/utils.py` → `@example/core` (condition d + f, if applicable).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Induction

**Observation:**  
In trajectory H19, the file path `sdk/src/payments/v1/generated/models/refund.ts` includes:  
- **Fact a** (directory after `sdk/src/` is `payments`) is **true**.  
- **Facts c** (`generated`) and **e** (`models`) are **true**.  
- **Fact f** (filename ends with `.py`) is **false**.  

**Submitted label:** `@example/quality` (incorrect).  

**Inferred conditions:**  
The correct team assignment depends on the **order of conditions**. If **a** (payments module) is evaluated **before** conditions involving `generated` or `models`, then the file belongs to `@example/payments`. However, if `generated`/`models` are prioritized, the label might be `@example/sdk-tooling`.  

**Unresolved ambiguity:**  
The feedback does not confirm whether `@example/payments` or `@example/sdk-tooling` is correct. Both are plausible depending on the condition order.  

---

### Skill for Future Cases  

> **Rule:**  
> If a file path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`.  
> **Otherwise**, if the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`.  
> **Otherwise**, if the path starts with `sdk/tests/`, assign to `@example/quality`.  
> **Default:** `@example/core`.  

**Example application:**  
- `sdk/src/payments/...` → `@example/payments` (even with `generated/models`).  
- `sdk/tests/...` → `@example/quality`.  
- `sdk/src/.../generated/...` → `@example/sdk-tooling`.  

**Unresolved alternative:**  
If `generated`/`models` are considered part of the `payments` module, the label might still be `@example/payments`. This requires explicit condition ordering.  

**Cite:** H19 (incorrect submission of `@example/quality` for a `payments`-module file).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Induction

**Observation from Trajectory H20:**
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` triggered a correct label of `@example/core`.
- This path satisfies **condition a** (directory immediately after `sdk/tests/` is `payments`) but was assigned to `@example/core` instead of the expected `@example/payments`.

**Key Inference:**
- **Condition a** (directory is `payments` under `sdk/src/` or `sdk/tests/`) maps to `@example/core`, not `@example/payments`.
- **Condition b** (path starts with `sdk/tests/`) and **condition c/d/e** (contains `generated`, `v2`, or `models`) are not triggered in this case.
- The **default** (`@example/payments`) is overridden by the evaluation of **condition a** mapping to `@example/core`.

**Unresolved Alternatives:**
- The team assignment for `payments` directories under `sdk/tests/` (condition a) is ambiguous. It could be a special case for test files.
- No evidence yet confirms whether `@example/core` is the team for all `payments` directories or only for tests.

**Instance-Specific Guidance:**
- If a path satisfies **condition a** (directory is `payments` under `sdk/src/` or `sdk/tests/`), assign it to `@example/core`.
- Otherwise, follow the fallback logic: check for `generated`, `v2`, or `models` (conditions c/d/e), then use the default `@example/payments`.

**Provisional Skill (Markdown):**
```markdown
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a), assign to `@example/core`. Otherwise, if the path contains `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`. Default to `@example/payments`.
```
</trajectory_skill>