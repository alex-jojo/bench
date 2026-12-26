<trajectory_skill id="H01">


**Provisional Skill:**  
If the path starts with `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directories like `generated` or `models`. This overrides other conditions (e.g., `generated`/`models` in subdirectories) because condition **a** (immediate `payments` directory after `sdk/tests/`) is evaluated first.  

**Observations from H01:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Condition **a** is true (starts with `sdk/tests/payments/`), so the label should be **@example/payments**.  
- The submitted **@example/quality** was incorrect, as it mistakenly prioritized condition **b** (path starts with `sdk/tests/`) over **a**.  

**Unresolved Alternatives:**  
- No evidence rules out other labels for paths that satisfy **a**.  
- The presence of `generated`/`models` in subdirectories does not affect this rule.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Even if other facts (e.g., `generated`, `models`) are present, they do not override **a**.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
**Provisional Skill**:  
If the file path does not match condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`), **b** (starts with `sdk/tests/`), or contains any of **c**, **d**, or **e** (directories `generated`, `v2`, or `models` at any depth), assign the default label `@example/core`.  

**Observations from H02**:  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- Fails **a** (directory after `sdk/src/` is `orders`, not `payments`).  
- Fails **b** (starts with `sdk/src/`, not `sdk/tests/`).  
- Fails **c**, **d**, **e** (no `generated`, `v2`, or `models` in the path).  
- Fails **f** (filename ends in `.ts`, not `.py`).  

**Conclusion**: The default `@example/core` applies here. The submission of `@example/quality` was incorrect because **b** (which maps to `@example/quality`) is not satisfied.  

**Unresolved Alternatives**:  
- No evidence yet confirms whether `@example/sdk-tooling` applies to paths with `v1` or `codecs` directories.  
- Further examples are needed to validate if `@example/sdk-tooling` is triggered by `v2`, `models`, or `generated` directories.
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill:  
If the file path starts with `sdk/tests/`, assign it to `@example/quality`. This takes precedence over other conditions like the presence of `generated`, `models`, or `v2` directories.  

**Supporting Evidence**:  
- Trajectory H03: The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true), leading to the correct label `@example/quality`.  

**Unresolved Alternatives**:  
- It’s unclear whether paths containing `generated`, `models`, or `v2` (conditions **c**, **d**, **e**) would override this rule if condition **b** were false. This scenario has not been tested.  

**Instance-Specific Guidance**:  
- Prioritize condition **b** (path starts with `sdk/tests/`) first. If true, assign to `@example/quality` regardless of other directory components.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the path contains `generated`, `v2`, or `models` at any depth (conditions c, d, or e), assign to `@example/sdk-tooling`. This overrides conditions a and b, which are not met in this case. The incorrect submission of `@example/quality` suggests that generated code paths map to tooling, not quality.  

**Observations:**  
- Trajectory H04 confirms that paths with `generated`, `v2`, and `models` (e.g., `sdk/src/orders/v2/generated/models/dispatch.ts`) map to `@example/sdk-tooling`, not `@example/quality`.  
- Conditions a and b are irrelevant here due to the presence of `v2`, `generated`, and `models`.  

**Unresolved Alternatives:**  
- No evidence yet links `@example/core` to paths with `generated`/`v2`/`models`.  
- Future cases must clarify if `@example/core` applies to non-generated code or other patterns.  

**Instance-Specific Guidance:**  
Prioritize conditions c, d, or e (presence of `generated`, `v2`, or `models`) for `@example/sdk-tooling`. Avoid assuming `@example/quality` for generated code paths.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`. This is determined by **Condition a**, which prioritizes the `payments` directory immediately after `sdk/src/` or `sdk/tests/`.  

**Supporting Trajectory:**  
- **H05** confirms this rule, as the path `sdk/tests/payments/v2/...` matches Condition a and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) are not tested here but could override this rule if they appear in deeper paths. However, Condition a takes precedence in this case.  

**Instance-Specific Guidance:**  
Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. If true, assign `@example/payments` regardless of other directory components.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Future Cases

**Observation:**  
If a file path starts with `sdk/tests/` **and** contains a directory named `generated` or `models` at any depth, assign `@example/sdk-tooling`.  

**Supporting Evidence:**  
- **Trajectory H06** confirms this rule: the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` includes both `generated` and `models` directories, and the correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `sdk/tests/` + `v2` or `payments`) may also map to `@example/sdk-tooling`, but this hasn’t been tested.  
- The exact role of `v2` or `payments` in this logic remains unexplored.  

**Guidance:**  
Prioritize `@example/sdk-tooling` for paths starting with `sdk/tests/` and containing `generated` or `models`. Default to `@example/quality` if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If a path contains any of `generated`, `v2`, or `models` at any depth, assign it to `@example/sdk-tooling` **before** evaluating other conditions. This overrides the `payments` module detection (`a`) because the presence of these directories indicates generated code, which is handled by the SDK tooling team.  

**Evidence:**  
- Trajectory H07: Path includes `generated`, `v2`, and `models` → Correct team is `@example/sdk-tooling`, not `@example/payments`.  
- Rule: Conditions are evaluated in order, and `c OR d OR e` (generated/v2/models) takes precedence over `a` (payments module).  

**Unresolved Alternative:**  
If a path contains both `payments` (via `a`) and `generated` (via `c`), the team is `@example/sdk-tooling` (condition 1). This applies even if the file is in `sdk/src/payments/`.  

**Guidance for Future Cases:**  
Check for `generated`, `v2`, or `models` **first**. If present, assign to `@example/sdk-tooling`. Otherwise, proceed to evaluate `a` (payments module) or `b` (tests).
</trajectory_skill>

<trajectory_skill id="H08">


**Provisional Skill:**  
If the path starts with `sdk/tests/` and contains either `generated` or `models` directories, assign to `@example/quality`.  

**Observations from Trajectory H08:**  
- Path: `sdk/tests/orders/v1/generated/models/test_dispatch.py`  
- Conditions met:  
  - **b** (starts with `sdk/tests/`) ✅  
  - **c** (`generated` directory present) ✅  
  - **e** (`models` directory present) ✅  
- **Submitted label**: `@example/sdk-tooling` ❌ (incorrect)  
- **Correct label**: `@example/quality` ✅ (based on `b` + `c`/`e`)  

**Unresolved Alternatives:**  
- No evidence rules out `@example/core` as a default, but the presence of `generated`/`models` in a test path strongly indicates `@example/quality`.  
- `@example/payments` is excluded because the directory after `sdk/tests/` is `orders`, not `payments`.  

**Instance-Specific Guidance:**  
For paths under `sdk/tests/` with `generated` or `models` in their hierarchy, prioritize `@example/quality`. Avoid `@example/sdk-tooling` for such cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill:  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of deeper directories like `v2`, `generated`, or file extensions like `.py`.  

**Supporting Evidence**:  
- Trajectory **H09** confirms that `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` maps to `@example/payments` (correct feedback).  
- Rule **a** explicitly states that the directory immediately after `sdk/src/` or `sdk/tests/` being `payments` determines the module, overriding other path components.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., `generated` or `v2`) influencing the label, but **a** takes precedence in this case.  
- The team for paths outside `payments` (e.g., `sdk/tests/core/`) remains unspecified.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Path-to-Team Mapping

**Rule:**  
If the path starts with `sdk/tests/payments` (satisfying condition **a**), assign the label `@example/payments`.  

**Supporting Evidence:**  
Trajectory **H10** confirms this rule: the path `sdk/tests/payments/v1/custom/models/test_refund.py` was correctly labeled `@example/payments` because it matches condition **a** (the directory immediately after `sdk/tests/` is `payments`).  

**Unresolved Alternatives:**  
- Paths starting with `sdk/tests/` but **not** `payments` (e.g., `sdk/tests/auth/...`) may fall under other teams (e.g., `@example/quality` or `@example/core`) but are untested in this instance.  
- Paths containing `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) may require further rules, but no examples are provided here.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) for team assignment. If **a** is false, evaluate subsequent conditions (e.g., **b** for `sdk/tests/` paths) and default labels.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, **condition a** is triggered, assigning ownership to `@example/payments`. This overrides other potential conditions (e.g., `v1`, `custom`, or `.ts` filename) because the rule explicitly prioritizes the immediate `payments` directory after `sdk/src` or `sdk/tests`.

**Supporting Trajectory:**  
- **H11**: The path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition a (immediate `payments` directory after `sdk/src`). The correct team is `@example/payments`, not `@example/core` as submitted.

**Unresolved Alternatives:**  
- If a file path includes `generated`, `v2`, or `models` **and** falls under `sdk/src/payments/`, condition a still takes precedence. These other conditions (c, d, e) are **not evaluated** once a is true.  
- No evidence yet confirms whether `@example/core` applies to files outside `payments` directories (e.g., in `sdk/src/other_modules/`).  

**Instance-Specific Guidance:**  
Always check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first. If so, assign `@example/payments` immediately, ignoring deeper directories or file extensions.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If a file path contains the directory component `generated` at any depth, assign it to `@example/sdk-tooling`. This overrides other conditions like `v1` or `codecs` in the path. The presence of `generated` indicates auto-generated code, which is typically managed by the SDK tooling team.  

**Evidence:**  
- Trajectory H12: Path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes `generated`, but was incorrectly labeled `@example/quality`.  
- Unresolved: Whether `v1` or `codecs` could override `generated` in other scenarios (not tested here).  

**Default fallback:** If none of the conditions apply, use `@example/core`.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign `@example/payments`. This takes precedence over other conditions like `generated`, `v2`, or `models` in the path.  

**Evidence:**  
- Trajectory H13: Path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` triggered condition **a** (starts with `sdk/tests/payments/`), leading to `@example/payments`. The presence of `generated` (condition c) was irrelevant here because condition a was evaluated first.  

**Unresolved Alternatives:**  
- What if a path satisfies multiple conditions (e.g., starts with `sdk/tests/payments/` and contains `models`)? Condition a still takes priority.  
- No evidence yet confirms whether `generated` or `v2` would override condition a if it were not already met.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
**Skill:**  
When the path starts with `sdk/tests/payments/` (condition **a** is true), the correct team is **@example/payments**, not **@example/core**. The presence of `payments` as the immediate directory under `sdk/tests/` triggers condition **a**, which maps to **@example/payments**. The submission of **@example/core** for trajectory H14 was incorrect because the path satisfies condition **a**, not the default or other conditions.

**Supporting Trajectory:**  
- **H14** confirms that `sdk/tests/payments/...` maps to **@example/payments**, ruling out **@example/core** for this pattern.
```
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Instance-Specific Guidance**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the file is owned by `@example/payments`.  

**Supporting Evidence**  
- Trajectory H15: Path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` triggered condition **a** (immediate `payments` directory after `sdk/tests/`), leading to label `@example/payments`, which was confirmed correct.  

**Unresolved Alternatives**  
- If a path matches **a** but also contains `generated`, `v2`, or `models` directories (conditions c/d/e), it’s unclear whether those would override **a** (since the rules don’t specify priority beyond the first true condition).  
- The presence of `.py` (condition f) does not affect this case, as **a** was already satisfied.  

**Instance-Specific Guidance**  
Focus on the immediate directory after `sdk/src/` or `sdk/tests/`. If it is `payments`, assign to `@example/payments` regardless of deeper path components or filename.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`. This is confirmed by trajectory **H16**, where the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` met condition **a** (directory after `sdk/tests/` is `payments`) and the correct label was `@example/payments`, not `@example/quality` as submitted.  

**Unresolved Alternatives:**  
- Other conditions (e.g., **b**, **c**, **d**, **e**, **f**) may map to different labels, but the evidence here only confirms **a** → `@example/payments`.  
- No feedback yet confirms or rules out mappings for other conditions.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path-to-Team Mapping

**Observations from H17:**
- The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` contains:
  - `generated` (fact **c**)
  - `v2` (fact **d**)
  - `.py` filename (fact **f**)
- The correct label was `@example/sdk-tooling`.

**Rule Established:**
If a file has a `.py` extension (fact **f**) and appears in a directory containing **any** of `generated` (c), `v2` (d), or `models` (e), it is assigned to **@example/sdk-tooling**.

**Unresolved Alternatives:**
- What if a file has `models` (e) but no `.py` extension? (Not tested)
- Does `v2` alone (without `generated` or `models`) suffice for `@example/sdk-tooling`? (Unconfirmed)

**Instance-Specific Guidance:**
- Prioritize checking for **(c OR d OR e) AND f** first. If true, assign `@example/sdk-tooling`.
- If false, check **a** (payments directory) or **b** (sdk/tests/ path) next.
- Default to `@example/core` if all conditions fail.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Induction for File Ownership Assignment

**Observation**:  
The path `sdk/src/orders/v2/custom/models/dispatch.ts` triggered condition **d** (directory `v2`) and **e** (directory `models`), both of which are part of the third condition (`c OR d OR e OR f`). This condition maps to **@example/sdk-tooling**, not **@example/quality** (submitted).  

**Evidence**:  
- Condition **a** (directory `payments` after `sdk/src/`) is false (directory is `orders`).  
- Condition **b** (path starts with `sdk/tests/`) is false (path starts with `sdk/src/`).  
- Condition **d** and **e** are true (directories `v2` and `models` exist).  

**Unresolved Alternatives**:  
- The mapping of conditions to labels (e.g., `c OR d OR e OR f` → `@example/sdk-tooling`) is inferred but not explicitly stated in the task rules.  
- No direct rule links `v2` or `models` to `@example/sdk-tooling` in the problem description.  

**Guidance for Future Cases**:  
If a path contains `v2` or `models` as directory components (regardless of depth), assign **@example/sdk-tooling** unless a higher-priority condition (like **a** or **b**) is met. Avoid assuming `@example/quality` for paths with `v2`/`models` unless explicitly stated.  

**Example**:  
For `sdk/src/payments/...`, use **@example/payments** (condition **a**). For `sdk/tests/...`, use **@example/quality** (condition **b**). For paths with `v2`/`models`, use **@example/sdk-tooling** (condition **c OR d OR e OR f**). Default to **@example/core** otherwise.  

**Unresolved**:  
The exact label mappings for conditions **a**, **b**, and **c OR d OR e OR f** are not explicitly defined in the task rules, requiring inference from feedback.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/` (i.e., condition **b** is true), the team is **@example/sdk-tooling**. This is confirmed by trajectory **H19**, where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` was correctly labeled as `@example/sdk-tooling`.

**Supporting Evidence:**  
- **Trajectory H19** explicitly links a `sdk/tests/`-prefixed path to `@example/sdk-tooling`.  
- No other conditions (e.g., `a`, `c`, `d`, `e`, `f`) override this mapping in this case, as the path does not contain `payments`, `generated`, `models`, or `v2` directories, and the filename does not uniquely trigger another rule.

**Unresolved Alternatives:**  
- The mapping of `sdk/tests/` to `@example/sdk-tooling` is only confirmed here. Other paths under `sdk/tests/` (e.g., `sdk/tests/payments/...`) might fall under different rules (e.g., condition **a**).  
- The exact logic for other conditions (e.g., how `generated`, `models`, or `v2` directories map to teams) remains unspecified.  

**Guidance for Future Cases:**  
If a path starts with `sdk/tests/` and no deeper directory matches `payments`, `generated`, `models`, or `v2`, assign `@example/sdk-tooling`. Otherwise, evaluate deeper conditions.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Future Cases:**

If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign **@example/payments** regardless of deeper directory components like `v2`, `models`, or `generated`. This overrides other conditions (e.g., `models` or `.py` files) because condition **a** takes precedence in the evaluation order.

**Unresolved Alternatives:**  
- If a path includes `generated` or `v2` but **not** `payments` in the immediate `sdk/src/` or `sdk/tests/` directory, other teams might apply.  
- Files in `sdk/tests/payments/` also trigger **@example/payments** (per condition **a**), but this hasn’t been tested in the provided trajectory.  

**Supporting Trajectory:**  
- **H20** confirms that `sdk/src/payments/v1/...` maps to **@example/payments**.
</trajectory_skill>