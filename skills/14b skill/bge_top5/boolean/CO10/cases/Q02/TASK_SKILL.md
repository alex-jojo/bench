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

<trajectory_skill id="H15">


**Skill:**  
If the path starts with `sdk/src/` and the filename ends with `.py`, the team is `@example/payments`. This is supported by trajectory H15, where `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` was correctly labeled `@example/payments`. However, this contradicts the explicit rule that only files directly under `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` (condition a). The evidence here suggests an alternative rule exists, possibly based on the broader `sdk/src/` directory and `.py` files, but this remains untested against other examples. Alternative explanations (e.g., business logic in filenames) are unresolved.  

**Unresolved Alternatives:**  
- Whether the presence of `codecs` or `dispatch_codec` in the path/filename influences the label.  
- Whether other paths in `sdk/src/` with `.py` files also map to `@example/payments`.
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