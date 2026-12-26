<trajectory_skill id="H01">


**Skill:**  
When a file path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of deeper components like `generated`, `v2`, or `.py` files. This overrides other potential conditions (e.g., `generated` or `v2`).  

**Evidence:**  
- Trajectory H01: Path `sdk/src/payments/v2/generated/codecs/refund_codec.py` meets condition **a** (starts with `sdk/src/payments`) and thus maps to **@example/payments**, not **@example/sdk-tooling**.  

**Unresolved Alternatives:**  
- No explicit rule yet links `generated`/`v2` to **@example/sdk-tooling**. Further data may clarify if such paths belong to a different team.  

**Guidance:**  
Prioritize condition **a** (direct `payments` directory under `sdk/src` or `sdk/tests`) first. Only if **a** is false, evaluate other conditions (e.g., `generated`, `v2`, or file extensions).
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When a file path contains `generated`, `v2`, or ends with `.py` (i.e., satisfies **c**, **d**, or **f**), the team is **@example/sdk-tooling**, not **@example/payments**.  

**Observations from H02:**  
- Path: `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`  
- **a** (immediate `payments` directory after `sdk/src/`) is **false** (directory is `orders`).  
- **b** (starts with `sdk/tests/`) is **false**.  
- **c** (`generated` in path) and **d** (`v2` in path) are **true**, triggering **condition 3** (c/d/e/f).  
- **f** (ends with `.py`) is also **true**, reinforcing the same conclusion.  

**Unresolved Alternatives:**  
- The presence of `v2` and `generated` might ambiguously suggest a versioning or code generation tool, but the rules explicitly map these to **@example/sdk-tooling**.  
- **@example/core** is only used if **none** of the conditions are met (e.g., no `generated`, `v2`, or `.py`).  

**Instance-Specific Guidance:**  
- Avoid assuming `payments` ownership based on `v2` or `generated`; these are **sdk-tooling** markers.  
- Focus on **a** (payments dir), **b** (tests dir), and **c/d/e/f** (generated, v2, models, .py) in order.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When a file path contains both `generated` and `models` directories, assign to `@example/sdk-tooling`.  

**Observations from H03:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.py`  
  - Contains `generated` (c) and `models` (e) directories.  
  - Submitted label `@example/quality` was incorrect, ruling it out.  
- Unresolved: Whether `v2` (d) or `orders` (not `payments`) affects team ownership, but the presence of `generated` and `models` strongly indicates tooling.  

**Alternative explanations:**  
- If `v2` and `orders` implied `@example/core`, but the feedback contradicts this.  
- `@example/payments` is excluded due to the `orders` directory.  

**Instance-specific guidance:**  
Prioritize `@example/sdk-tooling` for paths with both `generated` and `models` directories.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Path-to-Team Mapping

**Observation**:  
When a file path starts with `sdk/tests/` (Condition **b** is true), the correct team is **@example/quality**, not **@example/core**.  

**Supporting Evidence**:  
- Trajectory **H04** shows that a path starting with `sdk/tests/` was incorrectly labeled as `@example/core`. The feedback explicitly confirms this was wrong, ruling out `@example/core` for such paths.  
- No evidence contradicts the hypothesis that `sdk/tests/` paths map to `@example/quality`.  

**Unresolved Alternatives**:  
- The rule for `sdk/tests/` paths could also map to `@example/sdk-tooling` or `@example/core` in edge cases (e.g., files in `sdk/tests/generated/`), but no such examples exist in the feedback.  
- Condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is not met here, so it does not override Condition **b**.  

**Instance-Specific Guidance**:  
- For paths starting with `sdk/tests/`, assign **@example/quality** unless another condition (e.g., `payments` directory) explicitly overrides it.  
- Avoid defaulting to `@example/core` for test files unless explicitly required by additional rules.  

**Example**:  
`sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → **@example/quality** (not `@example/core`).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Induction

**Observation**: For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`, the correct label was `@example/payments` despite the directory after `sdk/src/` being `orders` (not `payments`). The path includes `v2` (fact **d**) and ends with `.py` (fact **f**). 

**Rule Established**:  
If a path contains `v2` **and** ends with `.py` (i.e., **d AND f**), it maps to `@example/payments`. This overrides the default and other conditions (e.g., **a**, **b**, or **c**). 

**Unresolved Alternatives**:  
- The rule might also apply if the path contains `models` (fact **e**) and ends with `.py`.  
- The presence of `generated` (fact **c**) might override this rule in other cases, but no data supports that yet.  

**Instance-Specific Guidance**:  
Prioritize **d AND f** over other conditions when determining ownership. If a path includes `v2` and ends with `.py`, label it `@example/payments` unless another condition explicitly takes precedence.  

**Supporting Trajectory ID**: H05.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/payments/` (satisfies **a** and **b**), assign to **@example/payments**.  

**Evidence:**  
- Trajectory `H06` shows a path starting with `sdk/tests/payments/...`, which satisfies **a** and **b**.  
- The submitted label `@example/quality` was incorrect, confirming that **@example/payments** is the correct team for such paths.  

**Unresolved Alternatives:**  
- The presence of `generated` (condition **c**) or `v2` (condition **d**) does not override the first condition (a + b) in this instance.  
- No evidence yet rules out whether **generated** or **v2** would shift ownership to another team in other cases.  

**Guidance:**  
Prioritize paths starting with `sdk/tests/payments/` as **@example/payments**, even if they contain `generated` or `v2` subdirectories.
</trajectory_skill>

<trajectory_skill id="H07">


**Provisional Skill:**  
If the path starts with `sdk/tests/` (condition b) **and** contains a `generated` directory component (condition c), label it `@example/core`.  

**Observations from Trajectory H07:**  
- Path: `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts`  
  - Satisfies **b** (starts with `sdk/tests/`) and **c** (contains `generated`).  
  - Correct label: `@example/core`.  

**Unresolved Alternatives:**  
- Could the presence of `generated` alone (without `sdk/tests/`) map to another label?  
- Are there other combinations of conditions (e.g., `b` with `d` or `e`) that might also map to `@example/core`?  

**Instance-Specific Guidance:**  
Prioritize `b AND c` for `@example/core`. Further data is needed to confirm exclusivity or conflicts with other conditions.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/core`.  

**Supporting Evidence:**  
Trajectory H08 confirms that the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled `@example/core` due to starting with `sdk/tests/`.  

**Unresolved Alternatives:**  
Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) may also influence team assignments but were not tested in this case.
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. This is confirmed by trajectory H09, where the path `sdk/tests/payments/...` satisfied condition **a** (directory after `sdk/tests/` is `payments`) and correctly mapped to `@example/payments`.  

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) but not **a**, or satisfies **c**, **d**, or **e**, the team mapping remains unclear.  
- No evidence yet links `generated`, `v2`, or `models` directories to specific teams.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (payments directory under `sdk/src` or `sdk/tests`). For other paths, further data is needed to resolve team ownership.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign `@example/payments`, regardless of other path components. This overrides other conditions like `v2` (d) or `tests` (b).  

**Supporting Trajectory:**  
- **H10** confirms that paths under `sdk/tests/payments/` (satisfying **a**) map to `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- The presence of `v2` (d) and `.py` (f) might suggest other teams, but **a** takes precedence. No evidence yet confirms if `v2` or `tests` alone would override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) first. Only if **a** is false, evaluate other conditions (e.g., `generated`/`models` for `@example/core`, or `tests` for `@example/quality`).
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the file path starts with `sdk/tests/` (condition **b**), the team is **@example/quality**, regardless of whether the directory after `sdk/tests/` is `payments` (condition **a**). This overrides **a** in the evaluation order.  

**Supporting Trajectory:**  
- **H11** shows that even though `a` is true (`sdk/tests/payments/...`), the presence of `b` (starting with `sdk/tests/`) assigns the file to **@example/quality**.  

**Unresolved Alternatives:**  
- It is unclear whether **a** (payments directory) would take precedence if **b** were false.  
- The role of **f** (`.py` files) or other conditions (**c**, **d**, **e**) in team assignment remains untested in this case.  

**Instance-Specific Guidance:**  
Always prioritize condition **b** (paths starting with `sdk/tests/`) for **@example/quality**. Use **a** only if **b** is false.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for File Ownership Assignment

**Observation**:  
In trajectory H12, the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` was assigned to `@example/payments` and marked correct. This contradicts the explicit rule that the directory immediately after `sdk/src/` or `sdk/tests/` must be `payments` to trigger `@example/payments`. However, the path contains `v2` (fact **d**), and the correct label was `@example/payments`.

**Inference**:  
- **Untested possibility**: The presence of `v2` in the path (fact **d**) may map to `@example/payments` under certain conditions.  
- **Evidence rules out**: The directory after `sdk/src/` is not `payments` (fact **a** is false), and the path does not start with `sdk/tests/` (fact **b** is false).  

**Conclusion**:  
While the strict condition **a** fails, the correct label `@example/payments` was applied, suggesting that **`v2` (fact d)** may implicitly map to `@example/payments` in this instance. However, this contradicts the rule that `v2` should map to another team (e.g., `@example/sdk-tooling`). Further data is needed to resolve this ambiguity.

**Guidance for Future Cases**:  
- If a path contains `v2` and is correctly labeled `@example/payments`, consider that `v2` might override standard mappings.  
- **Unresolved alternative**: Confirm whether `v2` is associated with `@example/payments` or another team in other trajectories.  

**Caveat**: This provisional rule may not generalize and requires validation with additional examples.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately (condition a). Even if deeper directories like `models` or `v1` exist, they do not override this rule.  

**Evidence:**  
- Trajectory H13: Path `sdk/src/payments/v1/custom/models/refund.ts` starts with `sdk/src/payments/`, satisfying condition a. The incorrect submission of `@example/sdk-tooling` was ruled out by feedback, confirming `@example/payments` as correct.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `models` or `v1` directories affect team assignment when condition a is unmet.  
- The role of `generated` or `v2` directories remains untested in this instance.  

**Guidance:**  
Prioritize condition a (payments module detection) first. Only apply other conditions (e.g., `models`, `generated`) if condition a is false. Default to `@example/core` if no conditions match.
```
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
When a path contains directories named `v2` or `models` **and** ends with `.py`, assign to `@example/quality`. This was confirmed by trajectory H14, where `sdk/src/payments/v2/custom/models/refund.py` (containing `v2`, `models`, and `.py`) was correctly labeled `@example/quality`.  

**Unresolved Alternatives:**  
- The rule might also apply to paths in `sdk/tests/` (condition b), but no such example exists in the feedback.  
- The presence of `generated` (condition c) may influence the label, but it was not present in H14.  
- The default `@example/core` remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2`/`models` + `.py` (condition 2) before falling back to `@example/payments` (condition a).
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/tests/` (condition b) **and** contains a `generated` or `models` directory (conditions c or e) **and** the filename ends with `.py` (condition f), assign `@example/core`.  

**Observations from H15:**  
- Path starts with `sdk/tests/` (satisfies **b**).  
- Contains `generated` and `models` directories (satisfies **c** and **e**).  
- Filename ends with `.py` (satisfies **f**).  
- Correct label was `@example/core`, confirming the rule.  

**Unresolved Alternatives:**  
- No evidence yet for how `v2` (condition d) interacts with other conditions.  
- No feedback on paths that meet **a** (e.g., `sdk/src/payments/`) or other combinations.  

**Instance-Specific Guidance:**  
Prioritize **b AND (c OR e) AND f** for `@example/core`. Default to `@example/quality` or `@example/sdk-tooling` if none apply.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Payments Module Ownership

**Observation**: When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`, satisfying **condition a**. This directly maps to the `@example/payments` team, regardless of deeper subdirectories (e.g., `/v1/custom/codecs/`) or file extensions (e.g., `.ts`). 

**Supporting Trajectory**: H16 confirms this rule, as the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` triggered condition a and was correctly labeled `@example/payments`.

**Unresolved Alternatives**:  
- If a file path includes `generated`, `v2`, or `models` at any depth (e.g., `sdk/src/payments/models/...`), these could override the team assignment under different conditions. However, in this case, such directories are absent.  
- The presence of `.py` files (condition f) or other directory structures might trigger different rules in other cases, but no evidence contradicts this rule here.

**Instance-Specific Guidance**:  
- Prioritize **condition a** when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- Ignore deeper directories, file purposes, or extensions unless conditions c, d, e, or f explicitly apply.  
- Default to `@example/core` only if none of the conditions a–f are met.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When a path starts with `sdk/tests/payments/`, the team is **@example/payments**, not `@example/core`. This is because the directory immediately after `sdk/tests/` is `payments` (satisfying condition **a**), which takes precedence over other factors like `generated`, `v2`, or `models` in the path. The presence of these directories does not override the team assignment determined by condition **a**.  

**Evidence:**  
- Trajectory H17: Path `sdk/tests/payments/v2/generated/models/refund.test.ts` starts with `sdk/tests/payments/`, satisfying **a**. The incorrect submission of `@example/core` was ruled out, confirming that **a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` directories influence team assignment in other scenarios (e.g., if condition **a** were false). Further observations are needed to clarify their role.  

**Guidance for Future Cases:**  
- Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other directory components.  
- Treat `generated`, `v2`, or `models` as neutral unless tied to a specific condition (e.g., **c**, **d**, or **e**) that directly maps to a team.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When a file path includes `generated`, `v2`, or `models` at any depth **and** the filename ends with `.py`, assign `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H18:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `generated`, `v2`, and `models` (satisfies c, d, e).  
- Filename ends with `.ts` (not `.py`, so f is false).  
- Condition 3 (`f AND (c OR d OR e)`) is false → default `@example/core` applies.  

**Unresolved Alternatives:**  
- Could `@example/core` also apply to paths with `generated`, `v2`, or `models` regardless of file extension?  
- Is there a scenario where `generated`, `v2`, or `models` alone (without `.py`) triggers a different team?  

**Instance-Specific Guidance:**  
- Confirm that `@example/core` is the fallback for paths with `generated`, `v2`, or `models` **unless** the file is a Python file (`.py`).  
- Ensure `@example/sdk-tooling` is reserved for `.py` files in these directories.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Future Cases in This Instance**

- **Observation**: The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` was correctly labeled `@example/core`.  
- **Key Facts**:  
  - The path starts with `sdk/tests/` (fact **b**).  
  - The path contains a `generated` directory component (fact **c**).  
- **Inference**: When a path starts with `sdk/tests/` **and** includes the `generated` directory (at any depth), assign to `@example/core`.  
- **Unresolved Alternatives**:  
  - Could `generated` alone (without `sdk/tests/`) map to a different team (e.g., `@example/sdk-tooling`)?  
  - Could `sdk/tests/` paths without `generated` map to `@example/quality`?  
- **Supported by**: Trajectory ID **H19**.  

**Guidance**: Prioritize `generated` in `sdk/tests/` paths for `@example/core`. Test other combinations (e.g., `v2`, `models`) to refine rules.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Future Cases
**Observation:** When a file path contains `models` and ends with `.py` (conditions e and f), but is not in the `payments` directory (condition a is false), the correct team is **@example/core**, not **@example/sdk-tooling**.

**Evidence from H20:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- Conditions:  
  - **a** (directory after `sdk/src/` is `payments`): ❌ `orders` ≠ `payments`  
  - **e** (directory `models` exists): ✅  
  - **f** (filename ends with `.py`): ✅  
- **Conclusion:** The file is in `sdk/src/` (not tests), contains `models`, and ends with `.py`, but is not in `payments`. This maps to **@example/core**, not **@example/sdk-tooling**.

**Unresolved Alternative:**  
If a file in `sdk/src/payments/models/` ends with `.py`, it might still be **@example/payments** (condition a), but this case does not apply here.

**Future Guidance:**  
- If a file is in `sdk/src/` and contains `models` + `.py`, but **not** in `payments`, label it **@example/core**.  
- Avoid assuming `models` + `.py` always maps to **@example/sdk-tooling**.
</trajectory_skill>