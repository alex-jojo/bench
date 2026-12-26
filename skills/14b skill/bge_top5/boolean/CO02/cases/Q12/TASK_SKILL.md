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

<trajectory_skill id="H13">


**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` (condition **a**). This overrides other conditions like **f** (`.py` files) or defaults.  

**Observations from Trajectory H13:**  
- The path `sdk/src/payments/v1/custom/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated`, `v2`, or `models` directories) in deeper paths.  
- `@example/core` might apply to files outside `payments` directories, but this case explicitly triggers **a**.  

**Future Guidance:**  
Prioritize **a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`. Only consider other conditions if **a** is false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the path starts with `sdk/tests/` **and** the filename ends with `.py`, assign to `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If neither, check for any occurrence of `generated`, `v2`, or `models` in the path (assign to `@example/sdk-tooling`). Default to `@example/core` if none apply.  

**Supporting Trajectory:**  
- H14: `sdk/tests/payments/v1/.../test_refund_codec.py` → satisfies `sdk/tests/` (b) and `.py` (f) → `@example/quality` confirmed.  

**Unresolved Alternatives:**  
- No evidence yet for when `generated`, `v2`, or `models` occur without `sdk/tests/` or `payments`.  
- No examples of `@example/core` being used.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Future Cases
If the file path starts with `sdk/tests/`, assign it to **@example/quality**. This is supported by trajectory **H18**, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` was correctly labeled as quality. 

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, or `payments` directories might suggest other teams (e.g., tooling or core), but the feedback confirms that `sdk/tests/` takes precedence here.  
- No evidence yet rules out other conditions (e.g., `generated` or `v2`) overriding this rule in different contexts.  

**Instance-Specific Guidance**:  
Prioritize the `sdk/tests/` prefix for quality ownership unless contradicted by explicit feedback.
</trajectory_skill>