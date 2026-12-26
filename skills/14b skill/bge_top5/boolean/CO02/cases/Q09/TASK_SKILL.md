<trajectory_skill id="H03">


**Provisional Skill for Path-to-Team Mapping**

**Observation:**  
In trajectory H03, the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was correctly labeled `@example/payments`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Fact c** (`contains "generated"` directory)  

**Rule Induction:**  
When a file is in `sdk/tests/` **and** contains the `generated` directory component (fact c), it maps to `@example/payments`. This overrides other potential mappings (e.g., `quality` or `core`) because the first true condition in the evaluation order determines the label.  

**Unresolved Alternatives:**  
- If a file in `sdk/tests/` lacks `generated` but has `models` (fact e), it may map to `@example/quality` (via condition 2: `e OR d`).  
- Files ending in `.py` (fact f) map to `@example/sdk-tooling` (condition 3).  

**Instance-Specific Guidance:**  
Prioritize checking for `sdk/tests/` **and** `generated` (condition 1) before evaluating `models` or `v2` (condition 2). Default to `@example/core` only if none of the conditions apply.  

**Example:**  
- `sdk/tests/.../generated/...` → `@example/payments`  
- `sdk/tests/.../models/...` → `@example/quality`  
- `sdk/src/payments/...` → `@example/payments` (via condition a)
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Path-to-Team Mapping**  
If a path contains both `v2` and `models` directory components **and** ends with `.py`, label as `@example/payments`.  

**Evidence from Trajectory H05**:  
- Path: `sdk/src/orders/v2/custom/models/dispatch.py`  
  - Contains `v2` and `models` (satisfies both conditions).  
  - Filename ends with `.py` (matches `f`).  
  - Feedback confirms `@example/payments` as correct.  

**Unresolved Alternatives**:  
- No evidence yet rules out other team labels for paths with `v2`/`models` + `.py`.  
- Need more examples to determine if this pattern is exclusive to `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize paths with `v2` and `models` + `.py` for `@example/payments`.  
- Default to `@example/core` unless other conditions (e.g., `a`, `b`) are explicitly met.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Path-to-Team Mapping

**Observation:**  
For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`, the correct label is `@example/payments`. This path does **not** satisfy condition `a` (the directory after `sdk/src/` is not `payments`), nor does it start with `sdk/tests/` (condition `b` is false). However, it contains the directory component `v2` (condition `d` is true), and the file is not `.py` (condition `f` is false). Despite this, the label `@example/payments` was confirmed correct.

**Inference:**  
This suggests that **paths containing `v2` in any directory (condition `d`) and not explicitly under `payments` (condition `a` false)** are still mapped to `@example/payments`. This overrides the default fallback logic, implying that **`d` alone is sufficient to assign `@example/payments`** in this instance.

**Unresolved Alternatives:**  
- The presence of `v2` may be a proxy for `payments`-related tooling, but this is not explicitly stated in the rules.  
- Other conditions (e.g., `c` or `e`) are not tested in this case and could override this behavior in other scenarios.  

**Instance-Specific Guidance:**  
- If a path contains `v2` (condition `d` is true), **prioritize `@example/payments`** even if it does not fall under `payments/`.  
- Verify whether `v2` is a reliable indicator for `@example/payments` or if this is an exception.  

**Supporting Trajectory ID:**  
- `H12` (confirmed correct label `@example/payments` for path with `v2` but not under `payments/`).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If a file path contains the directory component `generated` at any depth, assign it to `@example/sdk-tooling`. This is supported by trajectory H16, where the path included `generated` but was incorrectly labeled as `@example/core`. The presence of `generated` overrides the default and rules out other teams like `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v2` or `models` directories (facts d/e) map to specific teams.  
- The default `@example/core` applies only when none of the three conditions (a, b, c) are met.  

**Instance-Specific Guidance:**  
Prioritize `generated` (fact c) in path evaluation. For paths without `generated`, further conditions (e.g., `payments` in `sdk/src/`) may apply.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Path-to-Team Mapping**  
If a file is in a directory containing `models` **and** has a `.py` extension, assign to `@example/sdk-tooling`. Otherwise:  
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
2. If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. Default to `@example/core`.  

**Observations from H19**:  
- Path: `sdk/src/orders/v1/custom/models/dispatch.ts`  
- Contains `models` (satisfies e) but filename ends in `.ts` (fails f).  
- No `payments` directory (fails a), not in `sdk/tests/` (fails b).  
- Thus, condition 3 (e AND f) is unmet, defaulting to `@example/core`.  
- Submission of `@example/sdk-tooling` was incorrect, confirming that `e` alone is insufficient without `f`.  

**Unresolved Alternatives**:  
- Could `e` (models) alone map to `@example/core`?  
- Is `@example/sdk-tooling` reserved for generated code (c) or API versions (d)?  
- Are there exceptions for non-Python files in `models`?  

**Cite**: H19 invalidates the assumption that `e` alone triggers `@example/sdk-tooling`.
</trajectory_skill>