<trajectory_skill id="H01">


**Skill:**
- **Condition a** takes precedence: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of later directory names or filename.  
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/quality` only if **not** covered by condition a.  
- **Condition c** (any `generated` directory) maps to `@example/sdk-tooling`.  
- **Default** is `@example/core`.  

**Evidence:**  
- In trajectory **H01**, the path `sdk/tests/payments/...` satisfies **condition a**, so the correct label is `@example/payments`, not `@example/quality` (submitted).  
- This rules out mapping condition b to `@example/quality` when condition a is also true.  

**Unresolved Alternatives:**  
- No evidence yet on how conditions c/d/e map to labels (e.g., `generated` might override condition b).  
- Default behavior remains untested.  

**Guidance:** Always check condition a first. If false, proceed to condition b, then c/d/e, and default.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When a file path does not meet any of the specific conditions (a-f), the default team is `@example/core`.  

**Observations from H02:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- Conditions a (payments directory), b (tests prefix), c (generated), d (v2), e (models), f (.py) all fail.  
- The incorrect submission `@example/quality` was ruled out by feedback.  

**Unresolved Alternatives:**  
- The default team could be `@example/core` or another label not explicitly tested.  
- No evidence yet links `orders` directories to specific teams beyond the default.  

**Future Guidance:**  
If a path fails all conditions (a-f), assign `@example/core` unless evidence suggests otherwise.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/` (i.e., **condition b** is true), the correct team is `@example/quality`. This is confirmed by trajectory **H03**, where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/quality`.

**Rule Established:**  
- **If the path starts with `sdk/tests/`**, assign to `@example/quality`.  
- This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories) because condition b is evaluated **first** in the ordered sequence.

**Unresolved Alternatives:**  
- It is **not yet confirmed** how paths that satisfy **multiple conditions** (e.g., `sdk/tests/payments/...` or `sdk/src/payments/...` with `generated` directories) are resolved.  
- The mapping of **conditions a, c, d, e** to labels (e.g., `@example/payments`, `@example/sdk-tooling`) remains untested in this example.  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (path starts with `sdk/tests/`) as the first check.  
- If false, proceed to check **condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`).  
- If neither applies, check for **any occurrence of `generated`, `v2`, or `models`** in the path (conditions c, d, e).  
- Default to `@example/core` if none apply.  

**Cited Trajectory:**  
- **H03** confirms the mapping of condition b → `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If a file path contains `generated`, `v2`, or `models` at any depth, assign to **@example/sdk-tooling**. Otherwise, check if it starts with `sdk/tests/` (assign to **@example/quality**) or falls under `sdk/src/payments/` (assign to **@example/payments**). Default to **@example/core** if none apply.  

**Evidence:**  
- Trajectory H04 shows a path with `generated`, `v2`, and `models`, which was incorrectly labeled **@example/quality**. Correct label is **@example/sdk-tooling**.  
- Unresolved: No explicit rules for `sdk/src/` paths outside `payments` or `tests`.  

**Unresolved Alternatives:**  
- Could `sdk/src/` paths with `orders` or other modules fall under **@example/core**?  
- Does `@example/sdk-tooling` apply only to generated code or also to non-generated code in `v2`/`models`?
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Path-to-Team Assignment

**Observation from H05**:  
When the path starts with `sdk/tests/payments/`, the directory immediately after `sdk/tests/` is `payments`, satisfying **condition a**. This directly maps to the label `@example/payments`, confirmed by correct feedback.

**Key Rule**:  
If the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly `payments`**, assign to `@example/payments` (condition a). This takes precedence over other conditions (e.g., `b` for paths starting with `sdk/tests/`).

**Unresolved Alternatives**:  
- What if a path starts with `sdk/src/payments/` but includes `generated/` or `models/`? Condition a still applies, but further testing is needed to confirm if deeper directories (e.g., `generated/models/`) override this.  
- Does `sdk/tests/payments/v2/...` (satisfying `d`) ever conflict with condition a? No, because condition a is evaluated first.

**Instance-Specific Guidance**:  
Prioritize **condition a** (payments directory directly under `sdk/src/` or `sdk/tests/`). Only if a is false, check subsequent conditions (e.g., `b` for `sdk/tests/` paths, `c` for `generated/`, etc.).
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Induction:**

- **Observation:** The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered `@example/sdk-tooling` as the correct label.
- **Key Facts Identified:**
  - `b` (starts with `sdk/tests/`) is **true**.
  - `c` (`generated` in path) and `e` (`models` in path) are **true**.
  - `f` (ends with `.py`) is **false**.
- **Condition Mapping:**
  - **Condition 1:** If `a` (path immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.
  - **Condition 2:** If `b` **and** (`c` OR `d` OR `e`) → `@example/sdk-tooling`.
  - **Condition 3:** If `f` (ends with `.py`) → `@example/core`.
  - **Default:** `@example/quality`.
- **Evidence:** The example satisfies **Condition 2** (`b` and `c`/`e`), leading to `@example/sdk-tooling`. This rules out other labels (e.g., `@example/payments` for `a`, `@example/core` for `f`).
- **Unresolved Alternatives:** No other observations are provided to confirm or refute the exact ordering of conditions or the role of `d` (`v2`). However, the example supports the hypothesis that `b` combined with `c`/`e` triggers `sdk-tooling`.

**Instance-Specific Guidance:**  
For files in `sdk/tests/` with `generated`, `v2`, or `models` in their path (at any depth), assign to `@example/sdk-tooling`. If none of these conditions apply, fall back to `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Future Cases:**

When a file path includes `generated`, `v2`, and `models` directories (at any depth), it belongs to **@example/sdk-tooling**, overriding earlier conditions like `sdk/src/payments/`. This is because generated code (e.g., auto-generated models) is typically managed by tooling teams rather than business modules.

**Evidence from Trajectory H07:**  
- Path: `sdk/src/payments/v2/generated/models/refund.py`  
- Matches `generated`, `v2`, and `models` (conditions c, d, e).  
- Correct label: **@example/sdk-tooling** (not `@example/payments`).  

**Unresolved Alternatives:**  
- No evidence rules out other combinations (e.g., `generated` + `.py` for `@example/quality`).  
- Prioritize conditions in order: check for `sdk/tests/` (b) → generated/v2/models (c/d/e) → `sdk/src/payments/` (a).  

**Instance-Specific Guidance:**  
Always evaluate conditions in the order:  
1. `sdk/tests/` (b) → `@example/quality`  
2. Presence of `generated`, `v2`, or `models` (c/d/e) → `@example/sdk-tooling`  
3. `sdk/src/payments/` (a) → `@example/payments`  
Default: `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Future Cases

**Observation:**  
If a file path starts with `sdk/tests/` (condition **b**), the correct label is **`@example/quality`**, not `@example/sdk-tooling`. This is inferred from the historical submission **H08**, where the path `sdk/tests/orders/v1/generated/models/test_dispatch.py` (which satisfies **b**, **c**, **e**, and **f**) was incorrectly labeled `@example/sdk-tooling`. The feedback confirms that the correct label must be a different team.

**Guidance:**  
- **Rule:** When the path starts with `sdk/tests/` (condition **b**), assign **`@example/quality`**.  
- **Unresolved Alternatives:** Other conditions (e.g., **a**, **c**, **d**, **e**, **f**) may override this if they apply, but **b** takes precedence in this case.  
- **Caveat:** This inference is based on a single observation. Further examples are needed to confirm this rule definitively.  

**Supporting Trajectory ID:** H08.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Rule:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`. This takes precedence over other conditions.  

**Supporting Evidence:**  
- Trajectory **H09** confirms that `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` maps to `@example/payments` because the directory immediately after `sdk/tests/` is `payments` (satisfies **a**).  

**Unresolved Alternatives:**  
- Other paths not starting with `payments` (e.g., `sdk/src/core/`, `sdk/tests/models/`) may require checking subsequent conditions (e.g., **b**, **c**, **d**, **e**, **f**) or defaulting to `@example/core`.  
- The presence of `generated`, `v2`, or `models` in the path (e.g., `sdk/tests/generated/models/file.py`) does not override **a** if **a** is true.  

**Future Guidance:**  
Always prioritize **a** (payment module check) first. If **a** fails, evaluate **b** (test suite check) or other conditions in order.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Determining Team Ownership Based on File Path

**Observations from Trajectory H10:**
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` is labeled `@example/payments` and confirmed correct.
- **Key condition met**: The directory immediately after `sdk/tests/` is `payments` (satisfies **a**).
- **Irrelevant components**: Deeper directories like `v1`, `custom`, `models` do not override the team assignment (per rule a).

**Guidance for Future Cases:**
- If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` **regardless of deeper directories**.
- **Unresolved alternatives**: Paths involving `generated`, `v2`, or `models` (conditions c, d, e) may require further checks if **a** is false, but **a** takes precedence.

**Example Rule Application:**
- Path: `sdk/tests/payments/models/file.py` → `@example/payments` (a is true).
- Path: `sdk/src/payments/v2/generated/file.py` → `@example/payments` (a is true, even with `v2` and `generated`).
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign it to `@example/payments`. This overrides other conditions (e.g., `v1`, `custom`, or non-`.py` files).  

**Observations from H11:**  
- Path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` ignored this rule, highlighting the need to prioritize condition **a** when `payments` is the direct subdirectory of `sdk/src/` or `sdk/tests/`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v1` or `custom` directories affect team ownership.  
- The role of `.ts` files in team assignment remains untested (condition **f** is not triggered here).  

**Future Guidance:**  
Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. If true, assign to `@example/payments`. Only consider other conditions (e.g., `generated`, `models`, `v2`) if **a** and **b** are false.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If a file path includes the `generated` directory **and** ends with `.py`, assign to `@example/sdk-tooling`.  

**Observations from H12:**  
- Path: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`  
  - Contains `generated` (fact **c**)  
  - Ends with `.py` (fact **f**)  
  - Neither `payments` (fact **a**) nor `sdk/tests/` (fact **b**) apply  
- **Condition 3** (c OR d OR e) AND f is satisfied, mapping to `@example/sdk-tooling`  
- Submission of `@example/quality` was incorrect, confirming `@example/sdk-tooling` is correct here  

**Unresolved Alternatives:**  
- No evidence yet links `generated` + `.py` to `@example/core` or `@example/quality`  
- Further examples may refine whether `v2` (d) or `models` (e) influence team assignments differently.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `.py` for `@example/sdk-tooling`. Avoid assuming `@example/quality` for files in `sdk/src/` unless `sdk/tests/` is explicitly present.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
When the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`. This is supported by trajectory **H13**, where the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` triggered condition **a** and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- If condition **a** is false but **b** (path starts with `sdk/tests/`) and **c**, **d**, or **e** (e.g., `generated`, `v2`, `models`) are true, the label might instead be `@example/sdk-tooling`.  
- If none of **a**, **b**, or **f** (`.py` file) apply, the default label `@example/quality` would be used.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) first. Only evaluate other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, even if the path includes other components like `generated` or `v1`. The presence of `tests/` (condition **b**) or `generated` (condition **c**) does not override condition **a** when evaluating in order.

**Supporting Trajectory ID:** H14  
**Unresolved Alternatives:**  
- If the file were in `sdk/src/payments/` (not `tests/`), condition **a** would still apply.  
- If the file were in `sdk/tests/` but not under `payments/`, condition **b** might map to a different team (e.g., `@example/core`).  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over **b** or **c**. Test files under `payments/` are owned by `@example/payments`.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`. This is supported by trajectory **H15**, where the path `sdk/tests/payments/v1/...` satisfied condition **a** and correctly mapped to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `generated`, `v2`, or `models` directories) or the default label remain untested in this case.  
- The presence of `test_` in the filename (fact **f**) or the `v1` directory (fact **d**) does not override the primary `payments` directory rule here.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign **@example/payments**. This takes precedence over other conditions.  

**Observations from H16:**  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- Condition **a** is true (immediately after `sdk/tests/` is `payments`).  
- The incorrect submission of `@example/quality` (Condition **b**) was ruled out, confirming that **a** overrides **b**.  

**Unresolved Alternatives:**  
- No evidence yet links `generated`, `v2`, or `models` to `@example/sdk-tooling` in this instance.  
- Default `@example/core` remains untested.  

**Future Guidance:**  
Prioritize Condition **a** (payments module) > Condition **b** (tests) > Condition **c/d/e** (generated/v2/models). Use `@example/core` only when none apply.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path-to-Team Assignment

**Observation from H17**:  
- The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` includes `generated` and `v2` (conditions c and d) and ends with `.py` (condition f).  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Rule Established**:  
If the path does **not** satisfy **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) or **b** (starts with `sdk/tests/`), and **contains** any of:  
- `generated` (c),  
- `v2` (d),  
- `models` (e),  
- or ends with `.py` (f),  
then assign **`@example/sdk-tooling`**.  

**Unresolved Alternatives**:  
- The exact order of evaluation for c, d, e, f (e.g., whether `v2` overrides `generated`) is not tested.  
- No evidence yet links `models` (e) or `.py` (f) alone to `@example/sdk-tooling` without other conditions.  

**Instance-Specific Guidance**:  
- Prioritize checking `a` and `b` first.  
- If false, check for **any** of c, d, e, or f (in any order) to assign `@example/sdk-tooling`.  
- Default to `@example/core` if none apply.  

**Cited Trajectory**: H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for This Instance

**Observation:**  
If a file path includes `v2` and `models` components (facts **d** and **e**), it is **not** owned by `@example/quality`. The incorrect submission for trajectory **H18** (path: `sdk/src/orders/v2/custom/models/dispatch.ts`) confirms this, as the label `@example/quality` was ruled out.

**Supported by:**  
- Trajectory **H18** (input path: `sdk/src/orders/v2/custom/models/dispatch.ts`, submitted `@example/quality`, feedback: `correct: false`).

**Unresolved Alternatives:**  
- The correct label for paths with `v2` and `models` could be `@example/sdk-tooling` or `@example/core`, but this instance does not provide enough data to distinguish between them definitively.  
- Paths in `sdk/src/` that do **not** include `payments`, `generated`, `v2`, or `models` may default to `@example/core` unless other conditions apply.  

**Instance-Specific Guidance:**  
Avoid labeling files with `v2` and `models` in their path as `@example/quality`. Further data is needed to determine whether such paths map to `@example/sdk-tooling` or `@example/core`.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for File Ownership Assignment

**Observation from Trajectory H19**  
- **Path**: `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`  
- **Label**: `@example/sdk-tooling`  
- **Key Facts**:  
  - **b** (path starts with `sdk/tests/`) ✅  
  - **f** (filename ends with `.py`) ✅  
  - **a** (directory after `sdk/tests/` is `payments`) ❌ (it is `orders`)  
  - **c, d, e** (no `generated`, `v2`, or `models` in path) ❌  

**Rule Induction**  
If a file path starts with `sdk/tests/` **and** ends with `.py`, it belongs to `@example/sdk-tooling`. This overrides other conditions like `a` (payments module) or `c/d/e` (generated/v2/models directories).  

**Unresolved Alternatives**  
- What if a file in `sdk/tests/payments/` ends with `.py`? Would it still be `@example/sdk-tooling` or `@example/payments`? (Untested.)  
- How are files in `sdk/src/` with `.py` endings classified? (Unspecified in this trajectory.)  

**Instance-Specific Guidance**  
- Prioritize **b AND f** for `@example/sdk-tooling`.  
- Only apply `@example/payments` if **a** is explicitly true (i.e., path is `sdk/src/payments/...` or `sdk/tests/payments/...`).  
- Use `@example/core` only if **c OR d OR e** is true (e.g., `generated/models/...`).  
- Default to `@example/quality` if none of the above apply.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v1/custom/models/refund.py` was correctly labeled `@example/payments` because it satisfies condition **a** (the directory after `sdk/src/` is `payments`).  

**Unresolved Alternatives:**  
- Other paths matching conditions **c**, **d**, or **e** (e.g., containing `generated`, `v2`, or `models` directories) may require further testing to confirm their team assignments.  
- The presence of `models` in this path does not override condition **a**, as **a** is evaluated first.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other conditions. Do not assume `models` or `v2` directories change the team assignment unless **a** is false.
</trajectory_skill>