<trajectory_skill id="H01">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directory components like `v2` or `generated`. This is because **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) takes precedence over other conditions (e.g., `v2`, `generated`, or filename type).

**Supporting Trajectory ID:** H01  
**Unresolved Alternatives:**  
- What if a file in `sdk/src/payments/generated/models/` had a conflicting label? The rule would still prioritize `payments` in the immediate parent directory.  
- No evidence yet confirms whether `sdk/tests/payments/` files also map to `@example/payments` (this case was not tested).  

**Instance-Specific Guidance:**  
- **Always** check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first.  
- Ignore deeper directories like `v2` or `generated` if condition a is met.  
- If none of the conditions apply, default to `@example/core` (untested in this case).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Path-based Team Assignment for SDK Files

**Observations from H02**:  
- Path starts with `sdk/tests/` (fact **b** is true).  
- Contains a `v2` directory (fact **d** is true).  
- Filename ends with `.test.ts` (fact **f** is false).  

**Condition Mapping**:  
1. **Condition 1**: `a AND f` → Assigns to `@example/payments`.  
   - *Unlikely here*: `a` is true (path starts with `sdk/tests/payments`), but `f` is false (not a `.py` file).  
2. **Condition 2**: `b AND d` → Assigns to `@example/quality`.  
   - *Matches H02*: `b` (tests) and `d` (v2) are both true.  
3. **Condition 3**: `c OR e` → Assigns to `@example/sdk-tooling`.  
   - *Not triggered*: No `generated` or `models` directories in the path.  

**Default**: `@example/core` (used if none of the above apply).  

**Guidance for Future Cases**:  
- Prioritize `b AND d` for test files in `v2` subdirectories under `sdk/tests/`.  
- If `a` is true (e.g., `sdk/src/payments/...`) and the file is a `.py`, assign to `@example/payments`.  
- Files with `generated` or `models` directories (facts **c** or **e**) go to `@example/sdk-tooling`.  

**Unresolved Alternatives**:  
- The exact logic for `a` (e.g., whether `sdk/tests/` vs `sdk/src/` matters) is not fully tested.  
- No evidence yet for when `c` or `e` alone would trigger `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Path Interpretation

**Observation**:  
When a file path starts with `sdk/tests/payments/` (satisfying **condition a**), the correct team is **@example/payments**, not **@example/quality** as previously submitted. This is confirmed by the feedback marking the quality label as incorrect for the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`.

**Key Rule**:  
- If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments` (condition a), the team is **@example/payments**.  
- This takes precedence over other conditions like **b** (path starts with `sdk/tests/`) or **f** (filename ends with `.py`), which may be true but are irrelevant here.  

**Unresolved Alternatives**:  
- The example does not confirm whether `sdk/tests/payments/` files in other subdirectories (e.g., `v1/`, `v2/`) still map to **@example/payments**.  
- No evidence rules out **@example/sdk-tooling** or **@example/core** for this path, but **@example/payments** is the only label consistent with the given feedback.  

**Instance-Specific Guidance**:  
- Prioritize **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) for labeling.  
- Avoid assuming **@example/quality** for test files in `payments/` unless explicitly indicated by other conditions.  

**Cited Trajectory**:  
- **H03**: Confirmed that `sdk/tests/payments/...` maps to **@example/payments**, not **@example/quality**.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: File Ownership Based on Path Components

**Observation:**  
For the path `sdk/src/orders/v1/generated/models/dispatch.py`, the following conditions apply:
- **Condition 3** (`(c OR d OR e) AND f`) is true:  
  - `c` (directory contains `generated`) ✔️  
  - `e` (directory contains `models`) ✔️  
  - `f` (filename ends with `.py`) ✔️  

**Mapping to Labels:**  
- **Condition 1 (a):** `@example/payments`  
- **Condition 2 (b):** `@example/quality`  
- **Condition 3:** `@example/core`  
- **Default:** `@example/sdk-tooling`  

**Key Insight:**  
Files with `generated`/`models` directories and `.py` extensions map to `@example/core`, not `@example/sdk-tooling`. The incorrect submission in **H04** reflects a misalignment with this rule.

**Unresolved Alternatives:**  
- Could `generated`/`models` files ever belong to `@example/sdk-tooling`?  
  - **Evidence Rules Out:** The path explicitly satisfies `c` and `e`, which map to `@example/core` per the task structure.  
- Could `@example/core` be a fallback for other conditions?  
  - **Unconfirmed:** No other trajectory data tests this scenario.  

**Guidance for Future Cases:**  
- Prioritize `c`/`e` + `.py` for `@example/core`.  
- Avoid assuming `@example/sdk-tooling` for files with synthetic/generated code.  

**Cited Trajectory:** H04 (incorrect submission: `@example/sdk-tooling`).
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the path starts with `sdk/tests/` **and** contains a `models` directory component, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If none, default to `@example/core`.  

**Supporting Trajectory:**  
- **H05**: Path starts with `sdk/tests/` and includes `models` → `@example/quality` (correct).  

**Unresolved Alternatives:**  
- What if a path starts with `sdk/tests/`, includes `models`, but also has `generated`? Does `@example/quality` still apply?  
- How are nested `models` directories (e.g., `v2/models/`) treated compared to shallow ones?  

**Instance-Specific Guidance:**  
Prioritize `sdk/tests/` + `models` for `@example/quality`. Avoid assuming `@example/payments` unless `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Team Assignment

**Observation:**  
In trajectory H06, the path `sdk/src/payments/v2/custom/models/refund.py` was correctly labeled `@example/sdk-tooling`. This path includes the directory components `v2` and `models` (conditions d and e) and ends with `.py` (condition f). The presence of `v2` or `models` in the path appears to override the module (`payments`) and filename suffix rules, assigning the file to the `@example/sdk-tooling` team.

**Rule Inference:**  
- **Condition 1:** If the path contains `generated`, `v2`, or `models` (any depth), assign to `@example/sdk-tooling`.  
- **Condition 2:** If the path starts with `sdk/tests/`, assign to `@example/quality`.  
- **Condition 3:** If the filename ends with `.py`, assign to `@example/core`.  
- **Default:** Assign to `@example/payments` (e.g., for paths in `sdk/src/payments/` without `v2`/`models`).  

**Evidence & Alternatives:**  
- **Supported:** The presence of `v2`/`models` in H06 confirms the first condition.  
- **Unresolved:** No evidence yet rules out other combinations (e.g., `generated` files in `sdk/tests/` might conflict with Condition 1 and 2).  
- **Untested Possibilities:** Files in `sdk/src/payments/` without `v2`/`models` may default to `@example/payments`, but this has not been observed.  

**Instance-Specific Guidance:**  
Prioritize `generated`, `v2`, or `models` in the path for `@example/sdk-tooling`. Use `sdk/tests/` for `@example/quality`, and `.py` filenames for `@example/core`. Default to `@example/payments` only when none of these apply.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Path to Team Assignment

**Observation**: When a path starts with `sdk/tests/payments/...` (e.g., `sdk/tests/payments/v2/custom/models/test_refund.py`), **condition a** is satisfied, and the team is determined solely by the `payments` directory. Other components like `v2`, `models`, or `.py` filenames are irrelevant. 

**Rule**:  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to **@example/payments** immediately, ignoring all other path components. This overrides other conditions (e.g., `v2`, `models`, or test files).

**Unresolved Alternative**:  
The presence of `v2` or `models` might suggest a different team (e.g., `@example/core` or `@example/sdk-tooling`), but **condition a** explicitly takes precedence. This is confirmed by the feedback on H07, where `@example/sdk-tooling` was incorrect despite `v2/models` in the path.

**Example**:  
- `sdk/tests/payments/v2/models/test_refund.py` → **@example/payments**  
- `sdk/src/payments/models/refund.py` → **@example/payments**  
- `sdk/tests/generic/v2/models/file.py` → **@example/core** (if condition a is not met).  

**Caveat**:  
Always check for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If found, no further analysis is needed.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), the owning team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`. Even if the file ends in `.py` (condition **f**) or contains `generated`, `v2`, and `models` (conditions **c**, **d**, **e**), **a** takes precedence.  

**Observation from H08:**  
- Path: `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- Submission of `@example/core` was incorrect because **a** unambiguously maps to `@example/payments`.  

**Unresolved Alternative:**  
If **a** were overridden by a higher-priority condition (e.g., `generated + v2 + models`), but this case confirms **a** is prioritized. No evidence supports such an override here.  

**Future Guidance:**  
Always prioritize **a** (immediate `payments` directory) over other conditions. Use `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If a path starts with `sdk/tests/` (condition **b**) and contains a directory component `v2` (fact **d**), the team is `@example/core`. This overrides the default `@example/sdk-tooling` assumption for test files.  

**Observations from H09:**  
- Path starts with `sdk/tests/` (b = true).  
- Contains `v2` (d = true).  
- The presence of `v2` triggers condition **c, d, or e**, mapping to `@example/core`.  
- Submitting `@example/sdk-tooling` was incorrect because `v2` overrides the test file default.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v2` exclusively maps to `@example/core` or if other combinations (e.g., `v2` + `models`) might shift the label.  
- Historical feedback for other paths with `sdk/tests/` but no `v2`, `generated`, or `models` would clarify the default behavior.  

**Instance-Specific Guidance:**  
For paths starting with `sdk/tests/`, prioritize checking for `generated`, `v2`, or `models` in any directory depth. If any of these are present, assign to `@example/core`. Otherwise, default to `@example/quality` or `@example/sdk-tooling` based on further rules.
</trajectory_skill>

<trajectory_skill id="H10">


**Provisional Skill:**  
If the path starts with `sdk/tests/` (condition **b**) and contains a directory component named `generated`, `v2`, or `models` (facts **c**, **d**, or **e**), assign `@example/quality`. This overrides the default `@example/core` and avoids mislabeling test files with generated code as core infrastructure.  

**Evidence:**  
- Trajectory **H10** shows `sdk/tests/.../generated/...` was mislabeled as `@example/core`, but the correct label is `@example/quality` due to the presence of `generated` (fact **c**) and the `sdk/tests/` prefix (fact **b**).  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v2` or `models` alone (without `generated`) would trigger `@example/quality`.  
- The role of `@example/sdk-tooling` remains untested in this instance.  

**Guidance:**  
Prioritize condition **b** (test path) combined with any of **c**, **d**, or **e** (generated/v2/models) for `@example/quality`. Default to `@example/core` only if none of these apply.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Path-to-Team Assignment

**Observations from Trajectory H11:**  
- **Path:** `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts`  
- **Submitted Label:** `@example/payments`  
- **Feedback:** Incorrect  

**Key Inferences:**  
1. **Condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is **false** (next directory is `orders`, not `payments`).  
2. **Condition b** (path starts with `sdk/tests/`) is **false** (starts with `sdk/src/`).  
3. **Conditions c, d, e** (presence of `generated`, `v2`, or `models` in any directory) are **true** (`v2` and `generated` are present).  

**Team Assignment Logic:**  
- The presence of **`generated`** or **`v2`** in the path (conditions c/d) likely maps to **`@example/sdk-tooling`**, not `@example/payments`.  
- Files in `sdk/src/` with `generated`/`v2` are **not** owned by the payments team.  

**Unresolved Alternatives:**  
- No evidence yet distinguishes between `@example/sdk-tooling` and `@example/quality` for paths with `generated`/`v2`.  
- Requires further examples to confirm if `generated`/`v2` consistently maps to `@example/sdk-tooling`.  

**Guidance for Future Cases:**  
- If a path contains **`generated`** or **`v2`** (at any depth), prioritize **`@example/sdk-tooling`** over `@example/payments`.  
- Default to `@example/core` only if no conditions apply.  

**Example Rule (Hypothesis):**  
> If a file contains `generated` OR `v2` in its path, assign to `@example/sdk-tooling`. Otherwise, use default logic.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When the path starts with `sdk/src/payments/` (satisfying **a**), the correct label is **@example/payments**, regardless of other directory components like `generated`, `v2`, or `models`.  

**Evidence:**  
- Trajectory H12: Path `sdk/src/payments/v2/generated/models/refund.ts` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- Incorrect submission of `@example/quality` was ruled out by feedback, confirming that **a** maps to **@example/payments**.  

**Unresolved Alternatives:**  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) might suggest other teams, but these are evaluated **after** **a** in the ordered conditions.  
- No evidence yet confirms how **b** (paths starting with `sdk/tests/`) or other combinations map to labels.  

**Guidance:** Prioritize **a** for `sdk/src/payments/` paths; default to **@example/core** only if none of **a**, **b**, or **c/d/e** apply.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
# Skill for Path-to-Team Assignment

**Observation:** When a path starts with `sdk/src/payments` (satisfies **a**) **and** contains `generated`, `models`, or ends with `.py` (satisfies **c**, **e**, or **f**), it maps to `@example/sdk-tooling`. This overrides the `@example/payments` default that would otherwise apply to `sdk/src/payments/...` paths.

**Evidence:**  
- Trajectory H13: `sdk/src/payments/v1/generated/models/refund.py` → satisfies **a**, **c**, **e**, and **f**. The presence of **c**/**e**/**f** triggers `@example/sdk-tooling` despite **a** being true.

**Unresolved Alternatives:**  
- What if a path satisfies **a** but **not** **c**/**e**/**f**? It would map to `@example/payments` (default).  
- What if a path satisfies **b** (starts with `sdk/tests/`) and **c**/**e**/**f**? Would **b** override **c**/**e**/**f**? Not yet tested.

**Guidance:** Prioritize **c**, **e**, or **f** over **a** when determining team ownership. Use **b** for test files (`sdk/tests/...`) unless overridden by **c**/**e**/**f**.
```
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for File Ownership Determination

**Observation from Trajectory H14:**  
For the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`, the correct team label is **`@example/sdk-tooling`**, not `@example/payments` or `@example/quality`. This implies that the presence of `payments` in the directory (satisfying **a**) **does not** directly map to `@example/payments`. Instead, the combination of **a** (directory after `sdk/tests/` is `payments`) and **f** (filename ends with `.py`) is sufficient to assign ownership to **`@example/sdk-tooling`**.

**Key Rule Derived:**  
If a file path satisfies **a** (immediately after `sdk/src/` or `sdk/tests/` is `payments`) **and** **f** (filename ends with `.py`), the team is **`@example/sdk-tooling`**. This overrides the default assumption that `payments` directories map to `@example/payments`.

**Unresolved Alternatives:**  
- It is unclear whether `@example/payments` would ever be used for files in `sdk/src/payments/...` (e.g., non-test files).  
- The role of **b** (paths starting with `sdk/tests/`) remains ambiguous in this context, as the example shows that `sdk/tests/payments/...` files are assigned to `@example/sdk-tooling`, not `@example/quality`.  

**Instance-Specific Guidance:**  
- Prioritize **a AND f** over **b** for files in `sdk/tests/payments/...`.  
- Treat `payments` in test directories as part of **SDK tooling**, not core business logic.  
- Further data is needed to confirm whether **b** (paths starting with `sdk/tests/`) maps to `@example/quality` for non-`payments` directories.  

**Example Skill Statement:**  
> If a file path satisfies **a** (immediately after `sdk/src/` or `sdk/tests/` is `payments`) **and** **f** (filename ends with `.py`), assign ownership to **`@example/sdk-tooling`**. This overrides the default mapping of `payments` directories to `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/src/` and the filename ends with `.py`, the team is `@example/payments`. This is supported by trajectory H15, where `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` was correctly labeled `@example/payments`. However, this contradicts the explicit rule that only files directly under `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` (condition a). The evidence here suggests an alternative rule exists, possibly based on the broader `sdk/src/` directory and `.py` files, but this remains untested against other examples. Alternative explanations (e.g., business logic in filenames) are unresolved.  

**Unresolved Alternatives:**  
- Whether the presence of `codecs` or `dispatch_codec` in the path/filename influences the label.  
- Whether other paths in `sdk/src/` with `.py` files also map to `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Path Evaluation**  
If the path starts with `sdk/tests/`, the team is `@example/quality` (not `@example/payments`), even if the path includes `payments` as a subdirectory. This overrides other conditions like directory components (`v2`, `models`) or filename patterns.  

**Evidence from Trajectory H16**:  
- Path: `sdk/tests/payments/v2/custom/models/refund.test.ts`  
- `sdk/tests/` prefix triggers condition **b** (path starts with `sdk/tests/`), mapping to `@example/quality`.  
- Submission of `@example/payments` was incorrect, confirming that the `sdk/tests/` prefix takes precedence over `payments` subdirectories.  

**Unresolved Alternatives**:  
- Could conditions involving `v2` or `models` override `sdk/tests/`? No evidence for this yet.  
- Could `payments` subdirectories under `sdk/tests/` ever map to `@example/payments`? Unconfirmed; current data suggests `@example/quality` is the only valid mapping for `sdk/tests/`.  

**Future Guidance**:  
Prioritize the `sdk/tests/` prefix as a definitive indicator of `@example/quality`, regardless of nested directories like `payments`, `v2`, or `models`.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Generated Python Files Belong to SDK Tooling

**Observations from Trajectory H17:**
- Path: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`  
  - Contains `generated` (fact **c**) and ends with `.py` (fact **f**).  
  - Does **not** match `payments` (fact **a**), nor start with `tests` (fact **b**).  

**Inferred Rule:**  
If a file is in a directory containing `generated`, `v2`, or `models` **and** ends with `.py`, it is owned by `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence yet rules out `@example/core` as a fallback.  
- No examples confirm if `v2` or `models` alone (without `.py`) trigger this rule.  

**Future Guidance:**  
Prioritize `@example/sdk-tooling` for `.py` files in `generated`, `v2`, or `models` directories. Default to `@example/core` only if none of these conditions apply.  

**Cited Trajectory:**  
- H17 (incorrect submission of `@example/quality` for a `generated/.py` file).
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Team Assignment

**Observation:**  
For the path `sdk/src/orders/v1/generated/models/dispatch.ts`, the correct label was `@example/core`. This implies that none of the first three conditions applied, triggering the default. The path contains `generated` (c) and `models` (e), but not `v2` (d) or `.py` (f), and does not match `a` (payments) or `b` (tests). 

**Established Rules:**  
1. **Condition 1:** If the directory immediately after `sdk/src/` is `payments` (a), assign to `@example/payments`.  
2. **Condition 2:** If the path starts with `sdk/tests/` (b) **and** contains `generated` (c) or `models` (e), assign to `@example/quality`.  
3. **Condition 3:** If the path contains `v2` (d) **and** ends with `.py` (f), assign to `@example/sdk-tooling`.  
4. **Default:** If none of the above apply, assign to `@example/core`.  

**Unresolved Alternatives:**  
- It is unclear whether `generated` (c) or `models` (e) alone could trigger `@example/quality` without `b`.  
- The role of `v2` (d) in Condition 3 is tightly coupled with `.py` (f), but its necessity is not tested here.  

**Instance-Specific Guidance:**  
- Prioritize `a` (payments) first, then check `b` (tests) with `c`/`e` for `@example/quality`, and finally `d` with `f` for `@example/sdk-tooling`.  
- Avoid assuming that `generated`/`models` alone (without `b`) or `v2` alone (without `.py`) are sufficient for non-default labels.  

**Cited Trajectory ID:** H18
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Path-to-Team Assignment

**Observation:**  
When a file path contains **`generated`**, **`v2`**, or **`models`** in any directory component (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`), the team is **`@example/sdk-tooling`**. This applies even if the path also satisfies other conditions (e.g., `payments` directory or `.py` filename).

**Supporting Trajectory:**  
- **H19** confirms that paths with `generated` or `v2` map to `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- If a path satisfies **both** `payments` (via `a`) and `generated/v2/models` (via `c/d/e`), the `generated/v2/models` condition takes precedence (as per ordered evaluation).  
- The exact order of conditions (e.g., whether `c/d/e` is checked before `a`) is critical but not explicitly defined in the task.  

**Instance-Specific Guidance:**  
Prioritize checking for **`generated`**, **`v2`**, or **`models`** in any directory depth first. If found, assign to `@example/sdk-tooling`. Otherwise, proceed to evaluate other conditions (e.g., `payments` or `tests`).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of other directory components (e.g., `v1`, `custom`, `codecs`). This is determined by **condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`).  

**Supporting Trajectory:**  
- H20: Path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` → condition a is true, so label `@example/payments` is correct.  

**Unresolved Alternatives:**  
- If a path includes `generated`, `v2`, or `models` **and** starts with `sdk/src/payments/`, condition a still takes precedence. However, if `generated`/`v2`/`models` appear **without** `payments` in the immediate `sdk/src/` or `sdk/tests/` directory, other conditions may apply (not tested here).  

**Instance-Specific Guidance:**  
Prioritize condition a (check for `payments` directly under `sdk/src/` or `sdk/tests/`). Ignore deeper directory components unless condition a is false.
</trajectory_skill>