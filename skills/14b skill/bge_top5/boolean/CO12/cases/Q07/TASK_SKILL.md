<trajectory_skill id="H05">


**Skill:**  
If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, the team is `@example/core` unless the path directly belongs to `payments` (i.e., `sdk/src/payments/` or `sdk/tests/payments/`). However, this rule is untested for cases where `payments` and `generated/models/v2` coexist.  

**Observations from H05:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Conditions:  
  - `a` (directory after `sdk/tests/` is `payments`) is **true**.  
  - `b` (starts with `sdk/tests/`) is **true**.  
  - `c` and `e` (contains `generated` and `models`) are **true**.  
- Despite `a` and `b` being true, the correct label was `@example/core`, implying that paths with `generated/models/v2` in `tests/payments` default to `@example/core` (possibly overriding `a`/`b`).  

**Unresolved Alternatives:**  
- Does `a` (payments directory) take precedence over `c`/`e` (generated/models/v2)? The example suggests not.  
- Is the presence of `generated/models/v2` in `tests` a definitive signal for `@example/core`? This requires further testing.  

**Instance-Specific Guidance:**  
For paths in `sdk/tests/payments/` with `generated`, `v2`, or `models`, default to `@example/core` unless explicitly overridden by a more specific rule.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for This Instance

**Observation:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct label is `@example/payments`. This is confirmed by trajectory **H07**, where the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.  
- **Untested possibilities:** Whether other conditions (e.g., `generated`, `v2`, or `models` directories) override this rule are not confirmed by this trajectory.  
- **Evidence rules out:** No other label (e.g., `@example/quality`, `@example/sdk-tooling`) is supported for this pattern.  

**Future Guidance:**  
- For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  
- If a path matches **a** and **b** (e.g., `sdk/tests/payments/...`), prioritize **a** as the first condition.  
- Unresolved: Whether deeper directories (e.g., `generated`, `v2`) affect this rule in other cases.  

**Supporting Trajectory:**  
- **H07** confirms the rule for `sdk/tests/payments/...`.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Induction

**Observation**: The path `sdk/tests/payments/v2/generated/models/test_refund.py` was labeled `@example/core` correctly. This path meets the following conditions:
- **Condition 1**: Starts with `sdk/tests/` (b) and contains `generated`, `v2`, `models` (c, d, e) **and** ends with `.py` (f). This combination maps to `@example/core`.
- **Condition 2**: If the path starts with `sdk/src/` or `sdk/tests/` and the directory is `payments` (a), and ends with `.py` (f), it maps to `@example/payments`.
- **Condition 3**: If the file ends with `.py` (f) but doesn’t meet the above, it maps to `@example/sdk-tooling`.

**Conclusion**:  
When a file is in the `sdk/tests/` directory under `payments` and includes `generated`, `v2`, and `models` directories **and** ends with `.py`, label it `@example/core`. This overrides other conditions (e.g., `@example/payments`) due to the specific presence of generated test infrastructure.

**Unresolved Alternatives**:  
- Could `generated`, `v2`, and `models` in `sdk/src/` (not `tests`) map to a different team? Not tested here.  
- Does the presence of `generated` alone (without `v2`/`models`) affect the label? Unconfirmed.  

**Instance-Specific Guidance**:  
Prioritize files in `sdk/tests/payments/...` with `generated`, `v2`, and `models` as `@example/core`. If unsure, check for `.py` extension and fallback to `@example/sdk-tooling` or `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill Induction for Instance H16**

**Observation:**  
Path: `sdk/src/payments/v1/custom/models/refund.ts`  
Submitted label: `@example/sdk-tooling` (incorrect)  
Correct label: `@example/payments`  

**Key Inference:**  
- **Condition a** is satisfied: The path starts with `sdk/src/payments/`, making the module explicitly **payments**.  
- **Condition b** (starts with `sdk/tests/`) is false.  
- **Condition 3** (any occurrence of `generated`, `v2`, or `models`) is irrelevant here because **condition a** is evaluated first and takes precedence.  

**Rule Established:**  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of later directory components (e.g., `models`, `v1`) or file type (e.g., `.ts`).  

**Unresolved Alternative:**  
The presence of `models` might suggest a different team, but the priority of condition a overrides this. No evidence rules out `@example/payments` as the correct label here.  

**Future Guidance:**  
Always prioritize **condition a** (immediate `payments` directory under `sdk/src` or `sdk/tests`). Ignore later components like `models` or `v1` unless condition a is false.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the path starts with `sdk/tests/` **and** the directory immediately after `sdk/tests/` is `payments`, assign to `@example/payments`.  

**Supporting Trajectory:**  
- H18: Path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` meets both conditions (starts with `sdk/tests/` and has `payments` as the next directory), and the correct label was `@example/payments`.  

**Unresolved Alternatives:**  
- Could `v2` (fact d) or other directory components affect the team assignment? Not ruled out by this example.  
- What if the path starts with `sdk/src/payments/` instead of `sdk/tests/`? Not tested here.  

**Instance-Specific Guidance:**  
Prioritize paths starting with `sdk/tests/` and containing `payments` as the immediate subdirectory for `@example/payments`. Other conditions (e.g., `generated`, `models`, `v2`) are not decisive in this case.
</trajectory_skill>