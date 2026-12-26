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