<trajectory_skill id="H04">


The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated as follows:

1. **Condition a**: The directory after `sdk/src/` is `orders`, not `payments` → **False**.
2. **Condition b**: The path does not start with `sdk/tests/` → **False**.
3. **Condition c**: The path contains the directory `generated` → **True**.

Since condition c is true, the team is determined by the default for condition c. Based on the allowed labels and the feedback (submitted `@example/payments` was incorrect), the correct team is **@example/core**. 

**Skill**:  
If a file path contains the directory `generated`, the team is `@example/core`.  
**Unresolved Alternative**: If the path includes `v2` (condition d), the team might be `@example/core` or another label, but this requires further validation.  
**Instance-Specific Guidance**: Prioritize checking for `generated` directories when determining team ownership.
</trajectory_skill>

<trajectory_skill id="H08">


The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by evaluating the conditions in order. 

**Key Observations:**
1. The path starts with `sdk/tests/` (condition **b** is true), which directly maps to the team `@example/quality`.
2. While the path contains `generated` (condition **c** is true) and `v2` (condition **d** is true), these are secondary and do not override condition **b** since it is evaluated first.
3. The filename ends with `.py` (condition **f** is true), but this is irrelevant for team assignment in this case.

**Skill Induction:**
- **Confirmed Rule:** If the path starts with `sdk/tests/`, the team is `@example/quality`. 
- **Unverified Possibility:** If the path contains `generated` or `v2`, it might conflict with other conditions, but in this case, **b** takes precedence.
- **Instance-Specific Guidance:** Always prioritize condition **b** (path starts with `sdk/tests/`) over other conditions like **c** or **d**. 

**Final Answer:** `@example/quality` (correctly submitted and validated).
</trajectory_skill>

<trajectory_skill id="H12">


The file path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` is evaluated as follows:

- **Condition a** (directory after `sdk/src/` is `payments`) is **false** (it is `orders`).  
- **Condition b** (path starts with `sdk/tests/`) is **false** (it starts with `sdk/src/`).  
- **Condition c** (directory contains `generated`) is **false** (no `generated` in the path).  

Since none of the three conditions (a, b, c) are met, the **default** is applied. The correct label for this case is **`@example/payments`**, as confirmed by the feedback.  

**Skill Induction**:  
The default label `@example/payments` is used when none of the conditions (a, b, c) are satisfied. This suggests that paths not explicitly tied to `payments` via `sdk/src/payments/`, `sdk/tests/payments/`, or `generated`/`models`/`v2` directories default to `@example/payments`. However, this rule is untested for other cases and may not hold universally.  

**Unresolved Alternatives**:  
- Could the default be `@example/core` instead?  
- Are there other conditions (e.g., `d` or `e`) that might override the default?  

**Instance-Specific Guidance**:  
In this case, the default `@example/payments` was correct, but further testing is needed to confirm whether this applies broadly or is context-specific.
</trajectory_skill>

<trajectory_skill id="H15">


The file path `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` satisfies **condition b** (the path starts with `sdk/tests/`), which directly maps to the team `@example/quality`. 

**Skill Induction:**  
The path starts with `sdk/tests/` (condition b), so the team is `@example/quality`. The submitted label `@example/payments` was incorrect because it failed to recognize the `sdk/tests/` prefix.  

**Unresolved Alternatives:**  
If the path had included `generated/`, `v2/`, or `models/` directories, those conditions (c, d, e) might override b, but in this case, condition b is the first valid rule.  

**Instance-Specific Guidance:**  
Always check condition b first for paths starting with `sdk/tests/`. If condition b is true, the team is `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H16">


The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` is evaluated as follows:

1. **Condition a** (directory after `sdk/src/` is `payments`) is **false** (the directory is `orders`).
2. **Condition b** (path starts with `sdk/tests/`) is **false** (path starts with `sdk/src/`).
3. **Condition c** (directory contains `generated`) is **true** (the path includes `generated` in `sdk/src/orders/v1/generated/...`). 

Since **condition c** is the first true condition, the team is determined by `generated`. Based on the allowed labels and the structure of the problem, `generated` typically maps to `@example/sdk-tooling`. The submitted label `@example/core` was incorrect, confirming that the correct team is `@example/sdk-tooling`.

**Skill:**  
If a file path contains the directory `generated` at any depth, the team is `@example/sdk-tooling`. This is confirmed by the feedback ruling out `@example/core` for the given path. The team for `generated` is distinct from `core`, and the example path satisfies `generated` directly.  

**Instance-specific guidance:**  
- **`generated`** → `@example/sdk-tooling`  
- **`v2` or `models`** → `@example/core` or `@example/quality` (if conditions are met).  
- **`payments`** → `@example/payments` (if directory after `sdk/src/` is `payments`).
</trajectory_skill>