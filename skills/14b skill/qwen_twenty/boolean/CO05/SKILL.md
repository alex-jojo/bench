<trajectory_skill id="H01">


**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Otherwise, if the path contains `generated` or `models` directories, assign to `@example/sdk-tooling`. If the path includes `v2` and ends with `.py`, assign to `@example/core`. Default to `@example/quality`.

**Observations from H01:**  
- Path `sdk/src/payments/v1/generated/models/refund.py` satisfies **a** (starts with `sdk/src/payments`) → should map to `@example/payments`.  
- The submission `@example/sdk-tooling` was incorrect, confirming that **a** takes precedence over **c/e**.  

**Unresolved Alternatives:**  
- Could `generated/models` in deeper directories (e.g., `v1/generated/models`) still trigger **c/e** if **a** is false? Not in this case, as **a** was true.  
- No evidence yet for **d/f** (e.g., `v2/*.py`) or **b** (paths starting with `sdk/tests/`).  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) first. Only evaluate **c/e** (generated/models) if **a** is false.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill

- **If** the path does **not** meet condition `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`), **and** does **not** start with `sdk/tests/` (condition `b`), **and** does **not** satisfy `(generated OR v2 OR models) AND .py` (conditions `c`, `d`, `e`, `f`), **then** default to `@example/core`.  
  **Supporting trajectory**: H02 (incorrect submission of `@example/sdk-tooling` for a path with no matching conditions).  

**Unresolved alternatives**: No evidence rules out other labels (e.g., `@example/quality`) for paths with no matching conditions. This default is inferred from the feedback that `@example/sdk-tooling` was incorrect for this case.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the path starts with `sdk/tests/` and contains any directory component of `generated`, `v2`, or `models`, assign to **@example/quality**. This overrides `@example/sdk-tooling` (which requires `.py` files) and `@example/payments` (which requires `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`).  

**Evidence:**  
- Trajectory H03: Path starts with `sdk/tests/` (satisfies condition b), and contains `generated` and `v2` (satisfies c and d). The correct label is **@example/quality**, not `@example/sdk-tooling` (which would require `.py` files).  

**Unresolved Alternatives:**  
- The presence of `generated`/`v2`/`models` might also imply `@example/core` in other contexts, but current data confirms `@example/quality` for test files with these components.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill:  
**When a path starts with `sdk/tests/payments/` (satisfying condition a), the owning team is `@example/payments` regardless of deeper directories like `generated` or `models`.**  

**Evidence from trajectory H04**:  
- Path: `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **condition a** (starts with `sdk/tests/payments/`) and **fact f** (ends with `.py`).  
- The incorrect submission `@example/core` was ruled out, confirming that **condition a takes precedence** over other factors like `generated`/`models` directories or test files.  

**Unresolved alternatives**:  
- Could `generated`/`models` directories imply a different team (e.g., `@example/sdk-tooling`)? Not ruled out here, but **condition a is explicitly prioritized** in the task rules.  

**Instance-specific guidance**:  
- Always check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first. If true, assign `@example/payments`.  
- Deeper directories (e.g., `v1`, `generated`, `models`) are irrelevant for this condition.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Path-based Team Assignment for SDK Files

**Observation from H05**:  
When a path includes **`generated`** or **`v2`** (at any depth), the file is assigned to **`@example/sdk-tooling`**. This overrides other conditions like `payments` directories or `models` files.

**Rule**:  
If a path contains **`generated`** or **`v2`** (any depth), assign to **`@example/sdk-tooling`**.  
Otherwise, if the path starts with **`sdk/src/payments/`** or **`sdk/tests/payments/`**, assign to **`@example/payments`**.  
If the path contains **`models`** and ends with **`.py`**, assign to **`@example/quality`**.  
Default to **`@example/core`** for all other cases.

**Evidence**:  
- H05: Path includes `generated` and `v2` → `@example/sdk-tooling` (correct).  
- Unresolved: Whether `payments` directories override `generated`/`v2` in other contexts (not tested here).  

**Alternative Explanations**:  
- The priority of `generated`/`v2` might be context-dependent (e.g., only if in `sdk/tests/`).  
- Further examples are needed to confirm if `payments` directories are always secondary to `generated`/`v2`.
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill for This Instance**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**, regardless of other conditions like `v2` or `tests/`.  

**Evidence**  
- Trajectory H06: The path `sdk/tests/payments/v2/...` satisfies **a** (directory after `sdk/tests/` is `payments`). The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** maps to `@example/payments`.  
- Condition **b** (starts with `sdk/tests/`) is **not sufficient** to override **a** when both are true.  

**Unresolved Alternatives**  
- No evidence yet confirms whether `v2` (condition **d**) or `generated`/`models` (conditions **c**/**e**) would map to other labels like `@example/core` or `@example/quality`.  
- The filename ending in `.py` (condition **f**) is not yet tied to any label in this instance.  

**Guidance**  
Prioritize **a** > **b** > other conditions. Use `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Future Cases

**Observation:**  
When a file path includes the directories `v2` and `models` and ends with `.py` (i.e., satisfies facts **d**, **e**, and **f**), it is assigned to `@example/sdk-tooling`. This is the first condition evaluated in the ordered set of rules.

**Supporting Trajectory:**  
- **H07:** Path `sdk/src/payments/v2/custom/models/refund.py` satisfies **d**, **e**, and **f**, triggering the first condition and resulting in label `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- If a path satisfies **a** (e.g., `sdk/src/payments/...`) and **f** (`.py`), it would map to `@example/payments` (Condition 2). However, this was not tested in the given example.  
- The presence of `generated` (fact **c**) or `sdk/tests/` (fact **b**) would trigger Condition 3 (`@example/quality`).  

**Instance-Specific Guidance:**  
Prioritize checking for the presence of `v2` and `models` in the path **before** evaluating `payments`-related directories or test files. This ensures correct assignment to `@example/sdk-tooling` for generated model files.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for This Instance

**Rule:**  
If the path starts with `sdk/tests/`, assign `@example/core`.  
Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.  
Otherwise, if the path contains `generated`, `v2`, or `models` at any depth **and** ends with `.py`, assign `@example/sdk-tooling`.  
Default to `@example/quality` if none of the above apply.

**Evidence from Trajectory H08:**  
- Path: `sdk/tests/orders/v1/custom/models/test_dispatch.py`  
- Starts with `sdk/tests/` → Condition `b` is true → Label `@example/core` (correct).  
- No `payments` directory after `sdk/src/` or `sdk/tests/`, so `a` is false.  
- Contains `models` (fact `e`) and ends with `.py` (fact `f`), but `b` was evaluated first and triggered the label.  

**Unresolved Alternatives:**  
- Could `generated`, `v2`, or `models` with `.py` files (facts `c`, `d`, `e`, `f`) override `b`? Not in this case, as `b` was evaluated first.  
- No evidence yet for `@example/quality` or `@example/sdk-tooling` in this instance.  

**Instance-Specific Guidance:**  
Prioritize `sdk/tests/` paths for `@example/core`. Only evaluate deeper conditions (e.g., `payments`, `generated`, `models`) if `b` is false.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When a file path starts with `sdk/tests/` and contains both `generated` and `v2` directories (regardless of the immediate subdirectory), the `@example/payments` team is responsible. This applies even if the path does not directly fall under `payments/` (as in H09: `sdk/tests/orders/v2/generated/...`).  

**Supporting Evidence:**  
- **H09** confirms that `@example/payments` is correct for paths in `sdk/tests/.../v2/generated/...` despite not meeting condition `a`.  
- Conditions `b` (starts with `sdk/tests/`) and the presence of `generated`/`v2` (conditions `c` and `d`) likely trigger the `@example/payments` label in this instance.  

**Unresolved Alternatives:**  
- It is unclear whether the presence of `generated`/`v2` alone (without `payments/`) universally maps to `@example/payments` or if other factors (e.g., `tests` vs. `src`) influence the mapping.  
- The role of condition `a` (explicit `payments/` directory) remains ambiguous in this case.
</trajectory_skill>

<trajectory_skill id="H10">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, assign `@example/quality`. If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`. Default to `@example/core` otherwise.

**Observations:**  
- Trajectory H10 confirms that paths starting with `sdk/tests/payments/...` (satisfying **a** and **b**) map to `@example/payments`, not `@example/quality`.  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) in the path does not override **a** or **b** when evaluated in order.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `@example/sdk-tooling` applies to files in `generated/models/` (e.g., `test_refund.py` in H10). This requires further validation.  
- The default `@example/core` remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments directory) over **b** (tests prefix) and **c/d/e** (generated/v2/models). Use **b** only if **a** is false. Use **c/d/e** only if **a** and **b** are false.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Path Interpretation for Team Assignment

**Observations:**
- For the path `sdk/src/payments/v2/generated/codecs/refund_codec.ts`, the following facts are true:
  - **a**: The directory immediately after `sdk/src/` is `payments` (satisfies condition a).
  - **c**: A directory component is `generated`.
  - **d**: A directory component is `v2`.

- The submitted label `@example/payments` was marked **incorrect**, indicating that **condition a** was **not the first-matching rule** in the ordered conditions.

**Inference:**
- The presence of **`generated`** and **`v2`** in the path suggests the file is part of **auto-generated tooling** or **SDK infrastructure**, which aligns with `@example/sdk-tooling`.
- The **ordered conditions** likely prioritize **generated code** (`c` and `d`) over `a` (module-specific paths).

**Conclusion:**
- **Correct label**: `@example/sdk-tooling`.
- **Rule**: Files in `sdk/src/payments/v2/generated/...` are owned by `@example/sdk-tooling`, not `@example/payments`.

**Unresolved Alternatives:**
- No evidence rules out `@example/core` as a fallback, but the presence of `generated` and `v2` strongly implies tooling ownership.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the file path contains a directory named `models` at any depth, assign `@example/core`. Otherwise, check if the path starts with `sdk/tests/` (assign `@example/quality`) or if the directory immediately after `sdk/src/` is `payments` (assign `@example/payments`). If none of these, default to `@example/sdk-tooling`.  

**Supporting Trajectory:**  
- **H12:** Path includes `models` → assigned `@example/core` (correct).  

**Unresolved Alternatives:**  
- No evidence yet for cases where `models` co-occurs with `generated` or `v2`.  
- Unclear how `v2` or `generated` would override `models` if they appear deeper in the path.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When a file path includes any of the directories `generated`, `v2`, or `models` at any depth, assign it to `@example/sdk-tooling`. This overrides other conditions like `b` (paths starting with `sdk/tests/`) unless those directories are excluded. For example, in `sdk/tests/orders/v2/generated/models/dispatch.test.ts`, the presence of `v2`, `generated`, and `models` triggers `@example/sdk-tooling` even though the path starts with `sdk/tests/`.  

**Unresolved Alternatives:**  
- If `generated`, `v2`, and `models` co-occur with `payments` in the path, the priority of conditions (e.g., `a` vs. `c/d/e`) is unclear.  
- The exact mapping between conditions and labels (e.g., `b` → `@example/core`) requires further validation.  

**Supporting Trajectory:**  
- **H13**: Incorrectly labeled `@example/core` for a path containing `generated`, `v2`, and `models`, which should map to `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes any of the `generated`, `v2`, or `models` directories **and** ends with `.py`, assign `@example/sdk-tooling`.  

**Evidence:**  
- **Trajectory H14** confirms this rule:  
  - Path: `sdk/src/payments/v1/custom/models/refund.py`  
  - Contains `models` (satisfies `e`) and ends with `.py` (satisfies `f`).  
  - Matches the condition `(c OR d OR e) AND f` → assigned `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- If a path matches `a` (e.g., `sdk/src/payments/...`) **but** also includes `models`/`generated`/`v2`, it still falls under `@example/sdk-tooling` (not `@example/payments`).  
- No evidence yet confirms whether `@example/core` applies to files without `c`, `d`, `e`, or `f`.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` directories **and** `.py` files first. If unmet, evaluate `a` (payments module) or `b` (tests) next. Default to `@example/core` only when all other conditions fail.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for File Ownership Assignment

**Observation:**  
Paths starting with `sdk/tests/` are consistently assigned to `@example/core`, regardless of other directory components (e.g., `v2`, `models`). This is confirmed by trajectory H15, where `sdk/tests/orders/v2/custom/models/dispatch.test.ts` was correctly labeled `@example/core`.

**Rule:**  
1. **If** the path starts with `sdk/tests/` → Assign to `@example/core`.  
2. **Else if** any directory component is `generated`, `v2`, or `models` → Assign to `@example/sdk-tooling`.  
3. **Else if** the filename ends with `.py` → Assign to `@example/quality`.  
4. **Else** → Default to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `@example/sdk-tooling` applies to files with `generated`, `v2`, or `models` *outside* `sdk/tests/`.  
- No examples exist for `.py` files in `sdk/src/` or `sdk/tests/` to clarify overlaps between conditions 1 and 3.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix for `@example/core`. For other paths, check for `generated`, `v2`, or `models` in any directory depth. Only apply `@example/quality` if the filename ends with `.py` and none of the above conditions are met.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If a file path starts with `sdk/tests/`, assign to `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H16:**  
- The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` starts with `sdk/tests/` (condition **b** is true), so it maps to `@example/quality`.  
- The presence of `generated` and `models` (conditions **c** and **e**) is irrelevant here because condition **b** is evaluated first.  

**Unresolved Alternatives:**  
- Files in `sdk/src/payments/` (condition **a**) or with `generated`/`models` (conditions **c**/**e**) would override this logic.  
- No evidence yet confirms how `v2` (condition **d**) interacts with other conditions.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. Use condition **a** for `@example/payments` and condition **c**/**e** for `@example/sdk-tooling`. Default to `@example/core` only when none apply.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
# Skill for Path-to-Team Mapping

**Observation:** Paths under `sdk/tests/payments/` (even with nested `generated`/`models` directories) map to `@example/payments`, not the default `@example/core`.

**Evidence:**  
- Trajectory H17: `sdk/tests/payments/v1/generated/models/refund.test.ts` → `@example/core` (incorrect).  
  - Rule **a** applies: `sdk/tests/payments/` → module `payments` owns the file.  
  - `generated`/`models` directories are irrelevant here (per rule c/e, they are secondary).  

**Unresolved Alternatives:**  
- What if a file in `sdk/tests/payments/` is unrelated to payments logic? (Not addressed by current rules.)  

**Guidance:** Prioritize rule **a** (module from `payments` directory) over rule **b** (test files) or default. Use `@example/payments` for any file in `sdk/src/payments/` or `sdk/tests/payments/`, regardless of nested directories.
```
</trajectory_skill>

<trajectory_skill id="H18">


**Skill**: Files in `sdk/src` or `sdk/tests` with `generated`, `v2`, or `models` directories and ending in `.py` are owned by `@example/core`.  
**Evidence**: Trajectory H18 confirms this, as `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` was correctly labeled `@example/core`.  
**Unresolved**: Other combinations (e.g., `models` without `v2`) may also fall under this rule, but need further validation.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If a file path starts with `sdk/tests/` **and** contains a `models` directory at any depth, assign to `@example/sdk-tooling`.  

**Observations from H19:**  
- Path: `sdk/tests/payments/v2/custom/models/refund.test.ts`  
  - Starts with `sdk/tests/` (b = true)  
  - Contains `models` directory (e = true)  
  - Label: `@example/sdk-tooling` (correct)  

**Unresolved Alternatives:**  
- Could the presence of `payments` (a = true) override this rule? Not in this case, as the first matching condition (b AND e) takes precedence.  
- Other combinations (e.g., `generated` or `.py` files) remain untested.  

**Instance-Specific Guidance:**  
Prioritize `b AND e` over `a` for paths in `sdk/tests/`. Default to `@example/sdk-tooling` only if no other condition applies.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Induction

**Observations from Trajectory H20:**
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- Conditions evaluated:  
  - **a** (immediate directory after `sdk/src/` is `payments`) → **False** (directory is `orders`).  
  - **b** (path starts with `sdk/tests/`) → **False** (starts with `sdk/src/`).  
  - **c/d/e** (any depth has `generated`, `v2`, or `models`) → **False** (path has `v1`, not `v2`).  
- Default label applied (since all conditions fail).  

**Provisional Skill:**  
If a path does **not** meet condition **a** (directory after `sdk/src/` is `payments`), **b** (starts with `sdk/tests/`), or **c/d/e** (contains `generated`, `v2`, or `models` at any depth), then the **default label** applies. In this case, the submitted label `@example/sdk-tooling` was incorrect, so the **default must map to a different label** (e.g., `@example/core` or `@example/quality`).  

**Unresolved Alternatives:**  
- The exact default label (e.g., `@example/core` vs. `@example/quality`) is not determined by this example alone.  
- Future cases should prioritize checking conditions **a**, **b**, and **c/d/e** first, and use the default only if all fail.  

**Instance-Specific Guidance:**  
- Avoid assuming `@example/sdk-tooling` is the default.  
- Verify if the path’s structure (e.g., `orders`, `v1`) aligns with other teams’ ownership rules (e.g., `@example/core` for SDK infrastructure).
</trajectory_skill>