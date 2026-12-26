<trajectory_skill id="H01">


### Provisional Skill

If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments` (i.e., the path starts with `sdk/src/payments/` or `sdk/tests/payments/`), assign the label `@example/payments`. This is supported by trajectory **H01**, where the path `sdk/tests/payments/v2/...` satisfies condition **a** and was correctly labeled as `@example/payments`.

**Unresolved Alternatives**:  
- If a path starts with `sdk/tests/` but does **not** immediately follow with `payments` (e.g., `sdk/tests/utils/...`), the evaluation would fall to the next condition. However, this case is untested in the provided trajectory.  
- The presence of `generated`, `v2`, or `models` in deeper directories (e.g., `sdk/src/payments/v2/models/...`) would not override condition **a** unless it appears in a higher-level directory.  

**Instance-Specific Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only evaluate other conditions (e.g., `b`, `c`, `d`, `e`, `f`) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Team Assignment

**Observation:**  
If the file path starts with `sdk/tests/payments/`, the team is **`@example/core`**. This is supported by **trajectory H02**, where the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/core`.

**Unresolved Alternatives:**  
- Other paths in `sdk/src/payments/` or `sdk/tests/payments/` may fall under different teams (e.g., `@example/payments`), but no evidence rules this out.  
- The presence of `v1`, `codecs`, or `test` in the path does not override the team assignment in this case.  

**Instance-Specific Guidance:**  
Prioritize the first condition that matches the path structure. For paths starting with `sdk/tests/payments/`, assign to `@example/core`. If no condition matches, default to `@example/quality` or `@example/sdk-tooling` based on other directory components (`generated`, `v2`, `models`).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: 
**When the path starts with `sdk/tests/` (condition b) but does not match condition a (directory after `sdk/tests/` is `payments`), and the path includes `v2` (condition d), the correct team is not `@example/payments`. Instead, evaluate the presence of `v2` and the file's purpose in testing. If the file is part of a test suite for a module (e.g., `orders`), it may belong to `@example/quality` or `@example/sdk-tooling`, depending on whether the tests are for core functionality or tooling.**

**Evidence:**  
- Trajectory H03 shows that a path starting with `sdk/tests/` (condition b) and containing `v2` (condition d) was incorrectly labeled as `@example/payments`.  
- The correct team for such a file likely depends on whether the test is for a core module (`@example/core`) or testing infrastructure (`@example/quality`/`@example/sdk-tooling`).  

**Unresolved Alternatives:**  
- The presence of `v2` alone may not definitively determine the team without additional context (e.g., whether the file is a generated model or part of a tooling suite).  
- The exact mapping between conditions (e.g., `d` or `e`) and labels remains ambiguous without explicit rules for this instance.  

**Guidance:**  
- If a path starts with `sdk/tests/` and includes `v2`, prioritize `@example/quality` or `@example/sdk-tooling` over `@example/payments` unless the file directly relates to the `payments` module.  
- Further data is needed to distinguish between `@example/quality` and `@example/sdk-tooling` for test files in `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
**Provisional Skill for Path-to-Team Mapping**

If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly `payments`** (regardless of deeper subdirectories), assign to `@example/payments`. This is determined by **Fact a** (directory structure) and confirmed by trajectory H04. 

**Unresolved Alternatives**:  
- Paths under `sdk/tests/` but **not** in `payments` (e.g., `sdk/tests/auth/`) may map to other teams, but no evidence is provided here.  
- Files ending in `.py` (Fact f) or containing `generated`/`v2`/`models` (Facts c/d/e) could trigger other conditions, but these are not tested in this case.  

**Instance-Specific Guidance**:  
Prioritize **Fact a** (payments directory) first, then evaluate deeper structure or filename if a is false. Use `@example/core` as a fallback unless another condition explicitly matches.
```
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If a file path contains `v2` at any depth (e.g., `orders/v2/...`), it maps to `@example/sdk-tooling`, not `@example/payments`. The presence of `v2` overrides the `payments` module check (condition a) because `v2` satisfies condition 3 (c, d, or e).  

**Observations from H05:**  
- Path: `sdk/src/orders/v2/...` → `v2` is present (satisfies **d**).  
- Condition a (payments module) is false (directory after `sdk/src/` is `orders`, not `payments`).  
- Condition b (starts with `sdk/tests/`) is false.  
- Condition 3 (contains `v2`) is true → label `@example/sdk-tooling` (not `@example/payments`).  

**Unresolved Alternatives:**  
- If `v2` were not present, the default label (`@example/core`) might apply, but this case explicitly triggers condition 3.  
- No evidence rules out `@example/quality` here, but `sdk/tests/` is not in the path.  

**Future Guidance:**  
Prioritize `v2`, `generated`, or `models` in any depth over module-specific checks (a, b). Use `@example/sdk-tooling` for paths with these markers.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for File Ownership Assignment

**Observation:**  
When a file's path includes the directory component `generated` (at any depth), it is owned by the **@example/sdk-tooling** team. This is supported by trajectory **H06**, where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contained `generated` and was correctly labeled `@example/sdk-tooling`.

**Key Conditions:**  
- **c** (presence of `generated` directory) is the first true condition in the evaluation order for this case.  
- Other conditions (e.g., `a`, `b`, `d`, `e`, `f`) are either false or irrelevant to the team assignment in this context.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `d` or `e`) overriding this rule in different contexts.  
- The role of `v1` or `codecs` in the path remains untested for this task.  

**Guidance for Future Cases:**  
Assign `@example/sdk-tooling` if the path contains `generated` as a directory component. Prioritize this condition in evaluation order.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`, assign to `@example/quality`.  

**Supporting Trajectory:**  
- **H07** confirms this rule: the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` and includes `v2`, `generated`, and `models`, which maps to `@example/quality`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a`, `f`, or default) are untested in this case. For example, a file in `sdk/src/payments/` (matching `a`) would map to `@example/payments`, but this is not confirmed here.  
- Files ending in `.py` (matching `f`) might map to `@example/sdk-tooling`, but no feedback exists for this scenario.  

**Instance-Specific Guidance:**  
Prioritize `@example/quality` for test files in `sdk/tests/` with `generated`, `v2`, or `models` directories. Default to `@example/core` only if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments` (condition a). Other factors like `generated`, `v2`, or `models` in the path do not override this.  

**Observation from H08:**  
The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition a (directory after `sdk/tests/` is `payments`). The correct label is `@example/payments`, not `@example/quality`.  

**Unresolved Alternatives:**  
- Could there be a rule where `generated` or `v2` implies a different team? Not in this case, as condition a takes precedence.  
- Could `test_` in the filename imply `@example/quality`? No, as the filename is irrelevant for condition a.  

**Instance-Specific Guidance:**  
Always prioritize condition a (path starts with `sdk/tests/payments/`) over other factors. Use `@example/payments` for such paths.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the path does not satisfy condition **a** (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments`), does not satisfy **b** (i.e., does not start with `sdk/tests/`), and does not contain any of **c**, **d**, or **e** (i.e., no `generated`, `v2`, or `models` directories at any depth), **default to `@example/core`**.  

**Observations from Trajectory H09:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- **a** is false (directory after `sdk/src/` is `orders`, not `payments`).  
- **b** is false (starts with `sdk/src/`, not `sdk/tests/`).  
- **c/d/e** are false (no `generated`, `v2`, or `models` directories).  
- **f** is true (ends with `.py`), but **f is not a decision condition**—only **a**, **b**, and **(c/d/e)** are evaluated in order.  

**Unresolved Alternatives:**  
- The presence of `.py` (condition **f**) might suggest `@example/sdk-tooling`, but **f is not a decision rule**.  
- No evidence yet links `v1`, `custom`, or `codecs` to specific teams.  

**Guidance:**  
Stick to the ordered conditions **a → b → (c/d/e)**. If all fail, use the default `@example/core`. Avoid assuming team ownership from filename extensions or unrelated directory names.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for This Instance

**Observation:**  
Files containing `generated` or `models` directories in their path are owned by `@example/sdk-tooling`. The presence of these directories overrides other conditions (e.g., `.py` filename or `sdk/src/` prefix) for team assignment.

**Supporting Trajectory:**  
- **H10:** Path `sdk/src/orders/v1/generated/models/dispatch.py` includes `generated` and `models` directories. The submitted label `@example/core` was incorrect, confirming that `@example/sdk-tooling` is the correct team for such paths.

**Unresolved Alternatives:**  
- If a file contains both `generated` and `models`, does it still map to `@example/sdk-tooling`? (No evidence to rule out other teams in this case.)  
- Could `v2` directories (if present) override this rule? (Unconfirmed; no trajectory data includes `v2` in this context.)  

**Instance-Specific Guidance:**  
Prioritize `generated` or `models` directories in the path for `@example/sdk-tooling`. Ignore filename extensions (e.g., `.py`) or `sdk/src/` prefixes unless no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Path Interpretation

**Observations from H11:**
- The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` starts with `sdk/tests/` (fact **b** is true).
- The filename does not end with `.py` (fact **f** is false).
- The path contains a directory component `models` (fact **e** is true).
- The submitted label `@example/payments` was marked **incorrect**.

**Key Inference:**
- **Condition b** (path starts with `sdk/tests/`) maps to a team **other than** `@example/payments`. This rules out the assumption that all `sdk/tests/` paths are owned by `@example/payments`.
- The presence of `models` (fact **e**) may correlate with `@example/core` or `@example/quality`, but this requires further examples to confirm.

**Unresolved Alternatives:**
- The exact mapping of conditions (e.g., `b` alone vs. `b AND e`) to labels is ambiguous.
- No evidence yet links `models` in `sdk/tests/` to a specific team.

**Instance-Specific Guidance:**
- If a path starts with `sdk/tests/`, **do not default to** `@example/payments` unless explicitly confirmed by other conditions.
- Investigate if `models` in `sdk/tests/` consistently maps to `@example/core` or another team in future observations.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Instance-Specific Guidance**  
If a file path starts with `sdk/tests/` (condition **b**) and contains any directory component of `v2`, `models`, or `generated` (conditions **d**, **e**, or **c**), and the filename ends with `.py` (condition **f**), assign it to `@example/sdk-tooling`.  

**Observations from H12**:  
- Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies **b** (starts with `sdk/tests/`), **d** (`v2`), **e** (`models`), and **f** (ends with `.py`).  
- The submitted label `@example/core` was incorrect because **b** combined with **d/e/f** triggers **@example/sdk-tooling** (not the default).  

**Unresolved Alternatives**:  
- No evidence rules out `@example/quality` as a fallback if conditions are ambiguous, but the presence of **b** and **d/e/f** strongly implies **sdk-tooling**.  
- Historical feedback for this instance confirms that `@example/core` is invalid here.  

**Future Guidance**:  
Prioritize **b AND (d OR e OR c) AND f** for **@example/sdk-tooling**. Default to **@example/core** only if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This takes precedence over other conditions like `generated`, `models`, or `.py` extensions.  

**Evidence:**  
- Trajectory H13: Path `sdk/src/payments/v1/generated/models/refund.py` triggered `@example/payments` via condition **a** (directory after `sdk/src/` is `payments`).  
- Conditions **c** (generated) and **e** (models) were present but irrelevant because **a** was evaluated first.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `generated`/`models` paths under non-`payments` directories (e.g., `sdk/src/core/models/`) would map to another team.  
- The exact order of conditions (e.g., whether **a** is first) must be preserved for consistency.  

**Future Guidance:**  
Always prioritize condition **a** (payments directory) over other flags. Only apply fallback logic (e.g., `generated`, `models`) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for File Ownership Assignment

**Observation:**  
Paths starting with `sdk/tests/` (condition **b**) are assigned to **@example/quality**, as confirmed by trajectory **H14**.  

**Rule Established:**  
If a file's path begins with `sdk/tests/`, assign it to **@example/quality**. This takes precedence over other conditions (e.g., presence of `generated`/`models` or `.py` files) due to the ordered evaluation of conditions.

**Unresolved Alternatives:**  
- Files in `sdk/tests/` with `generated`/`models` directories **and** `.py` filenames might also trigger **@example/sdk-tooling** (condition 3), but this has not been tested in this instance.  
- The default **@example/core** remains untested for `sdk/tests/` paths.  

**Supporting Trajectory:**  
- **H14**: Confirmed that `sdk/tests/...` paths map to **@example/quality**.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) over other conditions when evaluating ownership. If **b** is false, check for `generated`/`models`/`v2` directories **and** `.py` filenames (condition 3). Default to **@example/core** only if all conditions fail.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If a file path contains a `models` directory component and ends with `.py`, assign `@example/sdk-tooling`. Files under `sdk/src/` with `payments` as the immediate subdirectory (not this case) go to `@example/payments`. The presence of `models` and `.py` overrides other conditions.  

**Evidence:**  
- Trajectory H15: Path includes `models` (fact e) and ends with `.py` (fact f), satisfying condition 3.  
- Incorrect submission of `@example/payments` was ruled out, confirming `@example/sdk-tooling` as the correct label for this pattern.  

**Unresolved Alternatives:**  
- No evidence yet for how `generated`, `v2`, or other combinations map to labels.  
- Default `@example/core` remains untested in this instance.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. The presence of `generated`, `v2`, or `models` in deeper directories does not override this, as condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is evaluated first.  

**Evidence:**  
- Trajectory H16: Path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggered condition **a** (immediate `payments` directory after `sdk/src/`), leading to correct label `@example/payments`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `generated` or `models`) ever override **a**? Not in this instance, but further examples would clarify.  
- Does the filename extension (e.g., `.ts`) influence the decision? No, as condition **f** (`.py` files) is unrelated here.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If a path starts with `sdk/tests/` (condition b) and contains either `generated` (c) or `v2` (d) at any depth, assign to `@example/sdk-tooling`. This is supported by **trajectory H17**, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfied condition b (starts with `sdk/tests/`) and both c (`generated`) and d (`v2`), leading to the correct label.  

**Unresolved alternatives:**  
- Whether other combinations (e.g., `sdk/src/` with `models` or `payments`) map to different labels remains untested.  
- The role of condition a (`payments` as the immediate directory after `sdk/src/` or `sdk/tests/`) is not confirmed here.  

**Instance-specific guidance:**  
Prioritize condition b (path starts with `sdk/tests/`) and check for presence of `generated` or `v2` directories at any depth. If met, assign to `@example/sdk-tooling`. Otherwise, evaluate remaining conditions.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction (H18):**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments` **before** considering other conditions. The presence of `payments` immediately after `sdk/src/` or `sdk/tests/` (condition **a**) takes precedence over `sdk/tests/` alone (condition **b**).  

**Evidence:**  
- The path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`).  
- Submitting `@example/sdk-tooling` (linked to **b**) was incorrect, confirming **a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms how conditions **c**, **d**, or **e** interact with **a** or **b**.  
- Default behavior remains undefined for paths not matching **a**, **b**, or other conditions.  

**Future Guidance:**  
Prioritize **a** > **b** > other conditions. Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Induction

**Observation:**  
In trajectory `H19`, the path `sdk/src/orders/v2/custom/models/dispatch.py` was correctly labeled `@example/core`. This path includes the presence of `v2` (d), `models` (e), and ends with `.py` (f), but none of the three conditions triggered the labels `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. This implies the conditions were structured to **exclude** these facts in this case, leading to the default label `@example/core`.

**Provisional Skill:**  
If a file path contains `v2` or `models` directories **and** ends with `.py`, but does **not** match any of the three explicit conditions for `@example/payments`, `@example/quality`, or `@example/sdk-tooling`, assign the default label `@example/core`.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `v2` and `models` alone would trigger a different label under other conditions (e.g., if combined with `generated` or `payments`).  
- The exact structure of the three conditions for this instance remains ambiguous, as the example does not fully align with the stated rules for fact usage.  

**Instance-Specific Guidance:**  
Prioritize the default label `@example/core` for files in non-payments modules with `.py` extensions, unless explicitly matched by other conditions (e.g., `generated` directories or `sdk/tests/`).
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (immediate `payments` directory after `sdk/src`). The incorrect submission of `@example/quality` was ruled out, confirming **@example/payments** as the correct label.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` directories override **a**.  
- No feedback distinguishes between `@example/sdk-tooling` or `@example/core` for paths under **a**.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory) over deeper directories (`generated`, `v2`, etc.) when determining ownership. Use **@example/payments** unless additional rules explicitly override it.
</trajectory_skill>