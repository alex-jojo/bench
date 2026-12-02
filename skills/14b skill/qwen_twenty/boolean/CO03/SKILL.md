<trajectory_skill id="H01">


### Provisional Skill for File Ownership Assignment

**Observation:**  
When a file path starts with `sdk/src/payments/` (satisfying **condition a**), the correct team is **`@example/payments`**, not the default or other labels like `@example/quality`.

**Supporting Evidence:**  
- **Trajectory H01** demonstrates this:  
  - Path: `sdk/src/payments/v2/generated/codecs/refund_codec.ts`  
  - **Condition a** is true (directory after `sdk/src/` is `payments`).  
  - Submitted label `@example/quality` was **incorrect**, confirming that **condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `generated` + `v2` directories) might map to `@example/sdk-tooling`, but this example does not test that.  
- No evidence yet rules out `@example/core` for files with `.py` extensions or `models` directories.  

**Guidance for Future Cases:**  
- Prioritize **condition a** (payment module under `sdk/src/`) for `@example/payments`.  
- Default to `@example/quality` only if **none** of the conditions (a, b, or others) are met.  
- Test other conditions (e.g., `generated` + `v2`) to refine mappings for `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Induction

**Observation:**  
For the file `sdk/src/payments/v2/custom/codecs/refund_codec.ts`, the correct team is `@example/quality`. The path includes the directory `v2` (satisfying **d**) and the filename ends with `.ts` (not `.py`, so **f** is false). This combination of **d AND NOT f** maps to `@example/quality`.

**Rule Established:**  
If a file's path contains the directory `v2` **and** the filename does **not** end with `.py`, the team is `@example/quality`. This overrides other conditions (e.g., **a** for `payments` or **b** for `tests`).

**Unresolved Alternatives:**  
- The presence of `v2` alone (without checking `.py`) or other conditions (e.g., **c** or **e**) might map to different teams, but this case confirms **d AND NOT f** → `@example/quality`.  
- Trajectory `H02` confirms this rule but does not rule out other combinations (e.g., `v2` with `.py` files).

**Instance-Specific Guidance:**  
Prioritize **d AND NOT f** when evaluating paths. If met, assign `@example/quality`. Otherwise, proceed to evaluate **a** (payments) or **b** (tests), with defaults for unclassified cases.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Skill for Path to Team Mapping

**Observation**: Files in `sdk/tests/` with `.py` extensions are assigned to `@example/quality`.

**Supporting Evidence**:  
- **Trajectory H03**: The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/` (satisfies **b**) and ends with `.py` (satisfies **f**). The correct label was `@example/quality`, confirming this rule.

**Unresolved Alternatives**:  
- **Condition a** (directory `payments` under `sdk/src/` or `sdk/tests/`) could also apply, but the test file's context overrides it.  
- **Other conditions** (e.g., `generated`, `v2`, or `models` directories) are not present in this case.  

**Instance-Specific Guidance**:  
- Prioritize **b AND f** (test files in `sdk/tests/` with `.py` extension) → `@example/quality`.  
- If **a** (directory `payments`) is present but **b** is false (e.g., in `sdk/src/payments/`), default to `@example/payments`.  
- For files not matching these, default to `@example/core` unless another condition (e.g., `generated` or `models`) applies.  
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Future Cases
When a file path starts with `sdk/src/payments/` (satisfying **a**) and ends with `.py` (satisfying **f**), the team is **@example/payments**, not **@example/quality**. The presence of `v2` (satisfying **d**) or other directories does not override this rule unless explicitly prioritized in the conditions. 

**Supporting Trajectory ID:** H04  
**Unresolved Alternatives:** The exact order of conditions (e.g., whether `d` or `a` takes precedence) is not fully clarified by this example. Future cases should confirm if `v2` or other directories alter this outcome.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill Induction:**  
When a file path contains any of `generated`, `v2`, or `models` at any depth (conditions c, d, e), the team is **@example/sdk-tooling**, even if the path starts with `sdk/tests/` (condition b). This overrides condition b. For example, `sdk/tests/orders/v1/custom/models/dispatch.test.ts` has `models`, so it maps to **@example/sdk-tooling**, not **@example/quality**.  

**Unresolved Alternatives:**  
- If a path matches multiple conditions (e.g., `sdk/src/payments/models/file.py`), only the first true condition (a) applies.  
- Files without any of a, c/d/e, or b (e.g., `sdk/src/core/utils/file.py`) default to **@example/core**.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` directories (conditions c/d/e) after verifying if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If none apply, check if the path starts with `sdk/tests/` (condition b). Otherwise, use the default **@example/core**.  

**Supporting Trajectory ID:** H05 (incorrect submission of **@example/quality** for a path with `models`).
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If a file path contains the directory `generated` at any depth (fact c), the owning team is **@example/sdk-tooling**. This is supported by trajectory H06, where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` (containing `generated`) was incorrectly labeled as `@example/quality`, confirming that `@example/sdk-tooling` is the correct team for such paths.  

**Unresolved alternatives:**  
- The presence of `v1` (fact d) or `models` (fact e) may influence team assignment in other cases, but no evidence exists to confirm their role here.  
- Paths without `generated`, `v1`, or `models` (e.g., `sdk/src/payments/...`) default to `@example/payments` unless overridden by other conditions.  

**Instance-specific guidance:**  
Prioritize fact c (`generated`) as the primary signal for `@example/sdk-tooling`. Avoid assuming `@example/quality` for paths under `sdk/src/` unless they explicitly start with `sdk/tests/` (fact b).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill:  
When a file path contains **both** `v2` and `models` directories **and** ends with `.py`, the team is **@example/quality**.  

**Supporting Evidence:**  
- Trajectory **H07** had the path `sdk/src/orders/v2/custom/models/dispatch.py`, which includes `v2`, `models`, and ends with `.py`. The correct label was **@example/quality**, confirming this rule.  

**Unresolved Alternatives:**  
- This rule does not yet distinguish between `@example/quality` and `@example/sdk-tooling` in cases where `v2`/`models` are present but without `.py` (e.g., `.js` files).  
- No evidence yet links `generated` or `payments` to `@example/core` or `@example/payments`.  

**Instance-Specific Guidance:**  
Prioritize the presence of `v2` + `models` + `.py` for **@example/quality**. If unresolved, default to `@example/core` or further analyze for `payments`/`tests` contexts.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` regardless of deeper directories like `generated` or `models`.**  

**Evidence:**  
- Trajectory H08: Path `sdk/src/payments/v1/generated/models/refund.py` matches condition **a** (immediate `payments` directory after `sdk/src/`), so `@example/payments` is correct despite containing `generated` and `models`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `generated` or `models`) override **a** in different cases? Not ruled out here, but **a** takes precedence per the task structure.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory) over deeper components like `generated` or `models`.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill

**Observation**: The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` contains the directory `generated`, which satisfies fact **c**. The submission of `@example/payments` was marked incorrect, indicating that **c** (presence of `generated`) takes precedence over **a** (payment module) in determining ownership.

**Rule**:  
If a path contains the directory `generated` (fact **c**), assign ownership to `@example/sdk-tooling`.  
Otherwise, check for **a** (payment module) or **f** (`.py` file) to determine ownership.  

**Evidence**:  
- Trajectory **H09** confirms that `generated` overrides `payments` in this case.  
- Alternative explanations (e.g., `v2` or `.py` being decisive) are unresolved but less likely given the feedback.  

**Future Guidance**:  
Prioritize **c** (generated directories) first, then **a** or **f**. Default to `@example/core` if none apply.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If a file path starts with `sdk/tests/`, contains both `generated` and `models` directories at any depth, and ends with `.py`, assign to `@example/core`. This overrides other conditions like `payments` directory checks. If none apply, default to `@example/quality`.  

**Evidence:**  
- Trajectory H10: Path `sdk/tests/payments/v1/generated/models/test_refund.py` met conditions: starts with `sdk/tests/` (b), contains `generated` (c) and `models` (e), and ends with `.py` (f). Despite `payments` (a) being true, the ordered rule prioritized `@example/core` over `@example/payments`.  

**Unresolved Alternatives:**  
- Could `v2` (d) or other combinations override this rule? Not tested in this case.  
- What if a path meets multiple conditions (e.g., `generated` and `v2`)? Priority order is unclear without further examples.  

**Instance-Specific Guidance:**  
Prioritize `@example/core` for test files in `generated/models` under `sdk/tests/`. Use `@example/payments` only if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` and no higher-priority condition applies.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Path-to-Team Mapping

**Observation**:  
If a file path starts with `sdk/tests/` (Condition **b**), it is assigned to `@example/sdk-tooling`, regardless of other directory components. This is confirmed by trajectory **H11**, where `sdk/tests/payments/v2/custom/models/test_refund.py` was correctly labeled as `@example/sdk-tooling` due to the `sdk/tests/` prefix.

**Rule**:  
1. **First Check**: If the path starts with `sdk/tests/` (Condition **b**), assign to `@example/sdk-tooling`.  
2. **Second Check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` **and** the filename ends in `.py` (Conditions **a** and **f**), assign to `@example/payments`.  
3. **Third Check**: If any directory component is `generated`, `v2`, or `models` (Conditions **c**, **d**, or **e**), assign to `@example/core`.  
4. **Default**: Otherwise, assign to `@example/quality`.

**Unresolved Alternatives**:  
- The interaction between `v2`/`models` and `payments` directories (e.g., `sdk/src/payments/v2/models/...`) is not tested.  
- Whether `generated` directories in `sdk/src/` (not `tests/`) should trigger `@example/core` remains unconfirmed.  

**Example**:  
- `sdk/tests/...` → `@example/sdk-tooling`  
- `sdk/src/payments/...file.py` → `@example/payments`  
- `sdk/src/generated/...` → `@example/core`  
- `sdk/src/core/...` → `@example/quality` (default)
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If a file's path includes a directory component `models` (condition e) **and** the filename does not end with `.py` (negation of condition f), then assign to `@example/quality`.  

**Evidence:**  
- Trajectory H12: Path includes `models` (e = true), filename ends with `.ts` (f = false). Feedback confirms `@example/quality` as correct.  
- This suggests that the presence of `models` combined with a non-`.py` file (e.g., `.ts`) triggers the quality team.  

**Unresolved Alternatives:**  
- Could `models` in a `payments` subdirectory (e.g., `sdk/src/payments/models/`) override this rule? Not tested here.  
- What if the file is in `generated/models/` (satisfies both c and e)? The current rule does not account for this.  

**Instance-Specific Guidance:**  
Prioritize `models` in the path and filename extension when evaluating ownership. Default to `@example/core` if none of the conditions apply.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When a path starts with `sdk/tests/payments/` (satisfies **a** and **b**), the team is **@example/payments**, regardless of other components like `.py` (f) or `models` (e). This takes precedence over other conditions.  

**Observations from H13:**  
- Path: `sdk/tests/payments/v1/custom/models/test_refund.py`  
- **a** (directory after `sdk/tests/` is `payments`) ✅  
- **b** (starts with `sdk/tests/`) ✅  
- **e** (`models` in path) ✅  
- **f** (ends with `.py`) ✅  

**Correct Label:** `@example/payments` (not `@example/quality` as submitted).  

**Unresolved Alternatives:**  
- No evidence rules out `@example/core` or `@example/sdk-tooling` in this case, but the ordered conditions prioritize **a** and **b** first.  

**Guidance for Future Cases:**  
- Always check if `sdk/tests/payments/` is the root directory first. If true, assign to `@example/payments`. Only consider other conditions (e.g., `models`, `.py`) if **a** and **b** are false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of other directory components like `generated` or `models`.  

**Evidence:**  
- Trajectory H14: The path `sdk/src/payments/v1/generated/models/refund.ts` starts with `sdk/src/payments`, satisfying condition **a**. This directly maps to **@example/payments**, ruling out **@example/core**.  

**Unresolved Alternatives:**  
- Could a deeper directory (e.g., `generated/models`) override condition **a**? No, as condition **a** is evaluated first and takes precedence.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (paths under `sdk/src/payments` or `sdk/tests/payments`) over other directory markers like `generated` or `models`.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/tests/` and contains a directory component of `generated`, `v2`, or `models`, or ends with `.py`, assign to `@example/quality`. Otherwise, default to `@example/core`.  

**Evidence:**  
- Trajectory H15: Path `sdk/tests/orders/v2/...` contains `v2` (fact d), triggering `@example/quality`.  
- Unresolved: No evidence yet for conditions involving `@example/sdk-tooling` or `@example/core` beyond this rule.  

**Alternatives:**  
- Files in `sdk/src/payments/...` (fact a) map to `@example/payments`.  
- Files with `.py` (fact f) in non-test paths may still default to `@example/core` unless another condition applies.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Future Cases**

- **Observation**: When a file path contains `generated` or `v2` (at any depth) **and** ends with `.py`, it is labeled `@example/payments`. This was confirmed by trajectory H16, where `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` matched these criteria and was correctly assigned to `@example/payments`.  
- **Untested Possibility**: Files in `sdk/src/payments/...` (condition `a`) might also map to `@example/payments`, but this has not been validated in the provided data.  
- **Excluded Possibility**: The presence of `models` (condition `e`) alone does not trigger `@example/payments`, as shown by the absence of such a mapping in the example.  
- **Default**: If none of the above conditions apply, the default is `@example/core`.  

**Instance-Specific Guidance**:  
Prioritize checking for `generated` or `v2` **and** `.py` in the path. If true, assign `@example/payments`. Otherwise, check if the path starts with `sdk/tests/` (assign `@example/quality`) or if the immediate directory after `sdk/src/` is `payments` (assign `@example/payments`). If none, use the default.  

**Unresolved Alternatives**:  
- Whether `sdk/src/payments/...` files also map to `@example/payments` remains untested.  
- The role of `models` in path classification is unclear and requires further data.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the path contains any directory named `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/` and the filename ends in `.py`, assign to `@example/quality`. However, the presence of `models` in the path (e.g., `models/test_dispatch.py`) overrides the `sdk/tests/` rule, making `@example/sdk-tooling` the correct label.  

**Observations from H17:**  
- Path includes `models` (satisfies condition e).  
- Filename ends in `.py` (satisfies f), but `models` takes precedence.  
- Submitted `@example/quality` was incorrect, confirming that `models` directs to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `v2` or `generated` also trigger `@example/sdk-tooling`? Not ruled out here.  
- Does `sdk/tests/` alone ever map to `@example/quality`? Unclear without further feedback.  

**Future Guidance:** Prioritize checking for `generated`, `v2`, or `models` in any directory before applying `sdk/tests/` or `.py` rules.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction for Instance H18**  
When a file path contains a directory component `models` (condition e), it **does not** map to `@example/sdk-tooling`. The incorrect submission for H18 (`@example/sdk-tooling`) was ruled out because the path included `models`, which triggers condition e. This suggests that condition e likely maps to a different team (e.g., `@example/core` or `@example/quality`). However, the exact mapping remains unresolved without further examples.  

**Unresolved Alternatives**:  
- Condition e could map to `@example/core` or `@example/quality`, but this cannot be confirmed with the current data.  
- The team for `@example/sdk-tooling` may be reserved for paths without `models`, `v2`, or `generated` components.  

**Guidance for Future Cases**:  
- If a path includes `models`, `v2`, or `generated` (conditions c, d, e), prioritize those conditions over `@example/sdk-tooling`.  
- Verify the mapping between conditions and labels using additional examples to resolve ambiguity.  

**Supporting Trajectory ID**: H18.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/tests/` (condition **b**), assign `@example/sdk-tooling`. This takes precedence over other conditions. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**) to assign `@example/payments`. If neither applies, check for any occurrence of `generated`, `v2`, or `models` in the path (conditions **c**, **d**, or **e**) to assign `@example/core`. Default to `@example/quality` if none apply.  

**Evidence**:  
- Trajectory H19 confirms that paths starting with `sdk/tests/` map to `@example/sdk-tooling`, even if they also satisfy condition **a** (e.g., `sdk/tests/payments/...`).  
- Alternative explanations (e.g., `@example/payments` for `sdk/tests/payments/...`) are ruled out by the feedback.  

**Unresolved Alternatives**:  
- No evidence yet on how `generated`, `v2`, or `models` in non-test paths (e.g., `sdk/src/...`) affect team assignment.  
- Default behavior (`@example/quality`) remains untested.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When a file path starts with `sdk/src/payments` (satisfies condition **a**), the owning team is **@example/payments**, regardless of other components like `generated` or `.py` files.  

**Observations from H20:**  
- Path: `sdk/src/payments/v1/generated/codecs/refund_codec.py`  
- **Condition a** is true (directory after `sdk/src/` is `payments`).  
- **Condition b** (starts with `sdk/tests/`) is false.  
- **Condition c** (contains `generated`) is true, but it is **not** the first condition evaluated.  

**Feedback Implication:**  
The incorrect submission of `@example/sdk-tooling` was based on `generated` and `.py` (conditions **c** and **f**), but **a** takes precedence. The correct label is `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated` or `v2`/`models` would override **a** in other cases.  
- Default behavior remains untested.  

**Future Guidance:**  
Prioritize **condition a** (paths under `sdk/src/payments` or `sdk/tests/payments`) first. Only consider other conditions if **a** is false.
</trajectory_skill>