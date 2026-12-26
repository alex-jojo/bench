<trajectory_skill id="H01">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This overrides other conditions like `v2` or `models` in the directory tree.  

**Evidence:**  
- Trajectory H01: Path `sdk/src/payments/v2/...` was correctly labeled `@example/payments`, confirming that subdirectories under `payments` do not override the team assignment.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `models`, or `v2` in non-`payments` contexts would trigger other teams (e.g., `@example/quality` or `@example/core`).  
- The role of `sdk/tests/` vs. `sdk/src/` in team assignment remains untested in this instance.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When the path starts with `sdk/tests/` **and** contains a `v2` directory component, the team is `@example/quality`. This is supported by trajectory H02, where the path `sdk/tests/payments/v2/...` was correctly labeled as `@example/quality`.  

**Unresolved alternatives:**  
- If `v2` is absent but `payments` is present (e.g., `sdk/tests/payments/...`), the team might be `@example/payments` (per condition a), but this remains untested.  
- The presence of `generated` or `models` (facts c/e) could trigger other teams, but no evidence exists for this case.  

**Guidance:**  
Prioritize paths starting with `sdk/tests/` and containing `v2` for `@example/quality`. Use `@example/payments` only if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` **and** `v2` is absent. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When a file path starts with `sdk/tests/payments/`, the owning team is **@example/payments**. This is determined by condition **a** (the directory immediately after `sdk/tests/` is `payments`).  

**Supporting Trajectory:**  
- **H03** confirms that paths under `sdk/tests/payments/` map to `@example/payments`, not `@example/quality`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `@example/sdk-tooling` or `@example/core`) for this path, but condition **a** takes precedence.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory structure) over general test paths (condition **b**) when `payments` is explicitly in the path.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill Induction (H04):**  
When a path contains `generated` or `models` at any depth (e.g., `sdk/src/orders/v1/generated/models/dispatch.py`), the correct label is **`@example/core`**, not `@example/sdk-tooling`. The presence of these directories indicates generated code or model definitions, which fall under core infrastructure rather than tooling. This overrides the default assumption that such paths might belong to tooling.  

**Unresolved Alternatives:**  
- Could `generated`/`models` paths belong to `@example/quality` if they contain test utilities? Unlikely, as the path is in `sdk/src/`, not `sdk/tests/`.  
- Could `@example/payments` be valid? No, as the directory after `sdk/src/` is `orders`, not `payments`.  

**Instance-Specific Guidance:**  
Prioritize `@example/core` for paths with `generated` or `models` (conditions c/e). Avoid assuming `@example/sdk-tooling` for these patterns.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`. This is supported by trajectory H05, where `sdk/tests/orders/v1/custom/models/dispatch.test.ts` was correctly labeled `@example/quality`. Other conditions (e.g., `models` in the path) are irrelevant here, as the `sdk/tests/` prefix takes precedence.  

**Unresolved Alternatives:**  
- Could `models` or `v1` in the path imply a different team? Not confirmed by this example.  
- Does `sdk/tests/` always map to `@example/quality`? This example supports it, but further data is needed to confirm exclusivity.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If a file path contains any directory named `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, assign to `@example/quality`. If the path starts with `sdk/src/payments/` and ends with `.py`, assign to `@example/payments`. Default to `@example/core`.  

**Supporting Trajectory ID:** H06  
**Observation:** The path `sdk/src/payments/v2/custom/models/refund.py` contains `v2` and `models` directories, satisfying the `@example/sdk-tooling` condition. This overrides the `payments` module and `.py` filename, confirming the rule's priority.  

**Unresolved Alternatives:**  
- Could `@example/payments` take precedence if `v2`/`models` are nested deeper?  
- Does `@example/core` apply to files without `generated`, `v2`, `models`, or `sdk/tests/`?  

**Instance-Specific Guidance:**  
Prioritize directories `generated`, `v2`, or `models` over `payments`/`.py` checks. Treat `sdk/tests/` as a strict `@example/quality` trigger.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
When the path starts with `sdk/tests/payments/`, **condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) is true, mapping to **@example/payments**. This takes precedence over **condition b** (path starts with `sdk/tests/`), which would map to **@example/sdk-tooling**. The presence of `payments` as the immediate subdirectory under `sdk/tests/` triggers condition a, overriding other conditions.  

**Observation from H07:**  
The path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies **condition a** (immediate `payments` under `sdk/tests/`), so the correct label is **@example/payments**, not **@example/sdk-tooling**.  

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` but **not** `sdk/tests/payments/`, condition b would apply.  
- If `generated`, `v2`, or `models` directories exist **and** the file is `.py`, condition 3 would apply.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` under `sdk/src/` or `sdk/tests/`) over **condition b** (paths starting with `sdk/tests/`). Use this hierarchy to avoid conflating `sdk/tests/` with `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H08">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments`. This is determined by **condition a** being true, which maps to the `payments` module. The example `H08` confirms this rule, as the path `sdk/src/payments/v2/generated/models/refund.py` satisfies condition a and should be labeled `@example/payments`, not `@example/core`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `generated`, `v2`, `models`, or `.py` in the filename) may override this rule if they appear in the three ordered conditions, but no evidence exists for such cases in this instance.  
- The exact structure of the three ordered conditions remains unspecified, so this rule is provisional and assumes condition a takes precedence.  

**Instance-Specific Guidance:**  
Prioritize `@example/payments` for paths starting with `sdk/src/payments` or `sdk/tests/payments`, regardless of deeper directory components like `v2`, `generated`, or `models`.
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill:**  
If a path starts with `sdk/tests/` (condition **b**), assign `@example/quality`. This is supported by trajectory **H09**, where the incorrect submission (`@example/sdk-tooling`) was made for a path starting with `sdk/tests/`. The correct label for such paths is `@example/quality`, as testing-related files likely fall under the quality team.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `v2` or `generated`) may override this rule for specific subdirectories, but no evidence is provided here.  
- The exact mapping of conditions to labels for non-`sdk/tests/` paths remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. Avoid conflating testing directories with tooling or core modules unless additional facts (e.g., `generated` or `models`) are present.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Induction for Path Labeling**

**Observation:**  
When a path starts with `sdk/tests/` (condition **b**) **and** contains `generated`/`v2`/`models` directories (conditions **c**/**d**/**e**) **and** ends with `.py` (condition **f**), the correct label is `@example/sdk-tooling`, **not** `@example/core`.  

**Evidence:**  
- Trajectory **H10** shows that `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies:  
  - **b** (starts with `sdk/tests/`)  
  - **c** (`generated` in path)  
  - **d** (`v2` in path)  
  - **f** (ends with `.py`)  
  - **but not a** (no `payments` directory) or **e** (`models` not present).  
- The incorrect submission of `@example/core` (mapped to **b**) was ruled out, confirming that **b** must be **lower priority** than a combination of **c/d/e + f**.  

**Guidance:**  
1. **Prioritize** `(c OR d OR e) AND f` over **b** when determining labels.  
2. If a path meets **b** but also has `generated`/`v2`/`models` and ends with `.py`, assign to `@example/sdk-tooling`.  
3. **Unresolved alternative:** If a path meets **b** but lacks `generated`/`v2`/`models`, it might still belong to `@example/core` (requires further validation).  

**Example Rule:**  
If `(c OR d OR e) AND f` is true → `@example/sdk-tooling`  
Else if **b** is true → `@example/core`  
Else if **a** is true → `@example/payments`  
Default → `@example/quality`
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill:**  
If the path contains a `generated` or `v2` directory component (at any depth), assign to `@example/sdk-tooling`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (rule a). If not, default to `@example/quality` or `@example/core` based on other criteria.  

**Observations from H11:**  
- Path: `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` contains `v2` and `generated`, triggering the `@example/sdk-tooling` rule.  
- Submission of `@example/payments` was incorrect, confirming that `generated`/`v2` paths do not belong to the payments team.  

**Unresolved Alternatives:**  
- No evidence yet links `models` (rule e) or `.py` files (rule f) to specific teams.  
- Rule a (`payments` directory) remains valid for paths like `sdk/src/payments/...`.  

**Instance-Specific Guidance:**  
Prioritize `generated`/`v2` for `@example/sdk-tooling`. Rule out `@example/payments` for paths not under `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill (Instance-Specific Guidance):**  
If the file path starts with `sdk/src/payments` (condition **a**), assign to `@example/payments`. This overrides other conditions like generated directories (`c`/`d`/`e`) or Python files (`f`). The presence of `generated`, `v2`, or `models` in the path does not override the `payments` module determination from **a**.  

**Unresolved Alternatives:**  
- Could the presence of `generated`/`v2`/`models` imply a different team (e.g., `@example/sdk-tooling`) if **a** were false?  
- Is `@example/quality` ever valid for paths with **a**?  

**Supporting Trajectory:**  
- **H12** confirms that `sdk/src/payments/...` paths are not assigned to `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the file path contains any directory named `generated`, `v2`, or `models` (conditions c, e, or d), the team is **@example/sdk-tooling**, regardless of other factors like being in `payments` (a). This is because generated code (e.g., models, v2) is typically managed by tooling teams.  

**Supporting Trajectory ID:** H13  
**Unresolved Alternatives:**  
- Could `payments`-related files in `sdk/src/payments/` (condition a) also map to `@example/payments`? Not confirmed here, as this example shows `generated`/`models` overrides it.  
- No evidence yet for `@example/quality` (b) or `@example/core` (default) in this instance.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/sdk-tooling`.  

**Observations from H14:**  
- The path `sdk/tests/payments/v1/...` satisfies condition **b** (starts with `sdk/tests/`).  
- The correct label `@example/sdk-tooling` aligns with this rule.  
- Condition **a** (directory after `sdk/tests/` is `payments`) is also true, but **b** takes precedence in evaluation order.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., presence of `generated`, `v2`, or `models`) override this rule? Not tested here.  
- The default label (`@example/core`) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths under `sdk/tests/`) for `@example/sdk-tooling`, even if other conditions (like **a**) are also true.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill Induction:**

The trajectory establishes that files in `sdk/src/` directories **not** named `payments` can still be assigned to `@example/payments` if they meet other criteria. Specifically, the example `H15` (path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`) was correctly labeled `@example/payments`, despite not satisfying condition **a** (directory after `sdk/src/` is `payments`). This suggests that **condition a is not the sole determinant** for `@example/payments`.

**Key Observations:**
- The example path does **not** meet **a** (immediate directory is `orders`, not `payments`).
- It does **not** meet **b** (starts with `sdk/tests/`).
- It does **not** meet **c**, **d**, or **e** (no `generated`, `v2`, or `models` in the path).
- It **does** meet **f** (filename ends with `.py`).

**Unresolved Alternative:**  
The evidence rules out the possibility that **f** alone determines the `@example/payments` label. However, it does not confirm whether **a** is the only condition for `@example/payments` or if other combinations (e.g., **f** with other factors) could also lead to this label. The example implies that **a** is not strictly required for `@example/payments`, but the exact mechanism remains unclear.

**Instance-Specific Guidance:**  
For future cases, prioritize **a** for `@example/payments`, but consider **f** (`.py` files) as a potential secondary signal if **a** fails. If no conditions match, default to `@example/core`. However, the example shows that `@example/payments` may be assigned even when **a** is false, so further data is needed to refine the rules.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill:**  
If the path starts with `sdk/tests/` and contains a `v2` or `models` directory component, assign to `@example/quality`. Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  

**Evidence:**  
- Trajectory H16: Path `sdk/tests/payments/v2/custom/models/refund.test.ts` contains `v2` and `models` (facts d and e), which overrides the `payments` directory (fact a) and justifies `@example/quality` over `@example/payments`.  
- Unresolved: The exact priority of conditions (e.g., whether `v2/models` in tests always triggers `@example/quality`) remains untested by this example alone.  

**Guidance:**  
Prioritize checks for `sdk/tests/` + `v2`/`models` (quality) before evaluating `payments` (payments). Use `@example/core` as a fallback if no conditions match.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill for Instance-Specific Labeling**

**Observation:**  
When a file path includes a `generated` directory component (fact c), it should be assigned to `@example/sdk-tooling`. This is supported by the trajectory ID H17, where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains `generated` and was incorrectly labeled `@example/quality`. The correct label is `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` (fact b), it maps to `@example/quality`, but this was not the case here.  
- The presence of `.py` (fact f) and `v1` (not fact d) does not override the `generated` rule in this instance.  

**Guidance for Future Cases:**  
Prioritize fact c (`generated` in any directory) over other conditions. If c is false, evaluate fact b (`sdk/tests/`). Default to `@example/payments` if none apply.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
### Provisional Skill for This Instance

**Observation:**  
When a file path contains any of the directory components `generated`, `v2`, or `models` (at any depth), the label `@example/core` is assigned. This is supported by trajectory **H18**, where the path `sdk/src/orders/v1/generated/models/dispatch.ts` included both `generated` and `models` directories, triggering the rule.

**Unresolved Alternatives:**  
- It is unclear whether the presence of multiple qualifying directories (e.g., both `generated` and `models`) affects the outcome compared to a single match.  
- The conditions for other labels (e.g., `@example/payments`, `@example/quality`) remain unspecified in this example.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in the path (at any depth). If any are present, assign `@example/core`. Otherwise, evaluate other conditions (e.g., `payments` directory, test paths) in order.
```
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill:**  
If a file's path contains both `generated` and `v2` directories (regardless of module or filename), assign it to **@example/sdk-tooling**.  

**Evidence:**  
- Trajectory **H19** confirmed this rule: `sdk/src/payments/v2/generated/codecs/refund_codec.py` (contains `generated` and `v2`) → `@example/sdk-tooling`.  
- This overrides condition **a** (module `payments`) and **f** (`.py` filename), as the presence of `generated` and `v2` takes precedence in the ordered conditions.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., `generated` + `models`) also map to `@example/sdk-tooling`? Not yet confirmed.  
- The exact ordering of conditions (e.g., `generated` + `v2` vs. `sdk/tests/`) requires further validation.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `v2` for `@example/sdk-tooling`. If uncertain, check for `sdk/tests/` (quality) or `.py` (core) next, defaulting to `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Path-to-Team Assignment

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This is confirmed by trajectory **H20**, where the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` correctly mapped to `@example/payments` due to condition **a** (immediate `payments` directory under `sdk/src/`).

**Untested Alternatives:**  
- Paths with `generated`, `v2`, or `models` directories **and** `.py` files (condition 3) could map to other teams (e.g., `@example/quality` or `@example/sdk-tooling`), but this has not been validated in the provided data.  
- The default `@example/core` remains untested in this instance.

**Rule:**  
- **First priority:** If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  
- **Fallback:** Check for `generated`, `v2`, or `models` directories **and** `.py` files (if any).  
- **Default:** Assign `@example/core` if no conditions apply.  

**Caveat:**  
This rule assumes `@example/core` is the fallback for all unclassified files. Further data is needed to confirm other condition mappings.
</trajectory_skill>