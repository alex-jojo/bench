<trajectory_skill id="H04">


The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). This matches the third condition in the ordered evaluation, making it the first true condition. The correct team is **@example/sdk-tooling**, as generated files are typically part of SDK tooling. 

**Skill Induction**:  
The path includes the `generated` directory, which triggers the third condition, assigning the team to `@example/sdk-tooling`. The filename ending in `.ts` (not `.py`) and the presence of `v2`/`models` do not override this. The default (e.g., `@example/core`) is only used if none of the conditions apply.  

**Unresolved Alternative**:  
If the path had no `generated`, `v2`, or `models` directories, the default would apply, but this case is resolved by condition c.  

**Instance-Specific Guidance**:  
Always check for `generated` directories first. If present, assign to `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H10">


The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` triggers the **generated** directory condition (c), which maps to the team `@example/core`. 

**Skill:**  
If the path contains a directory named `generated` (at any depth), the team is `@example/core`.  

**Evidence:**  
- The path includes `generated` in `sdk/src/orders/v1/generated/`, satisfying condition **c**.  
- The correct label `@example/core` was confirmed for this path.  

**Unresolved Alternatives:**  
- If `generated` were absent but `v2` or `models` were present, the team would differ (e.g., `@example/sdk-tooling` or `@example/quality`).  
- The filename ending in `.py` (condition **f**) does not override the team assignment when a higher-priority condition (like **c**) is met.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated` before other conditions. If `generated` is present, the team is definitively `@example/core`.
</trajectory_skill>

<trajectory_skill id="H16">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not satisfy any of the specific conditions (a-f) outlined in the task. None of the directory components match "payments", "generated", "v2", or "models", and the filename does not end with `.py`. Since no conditions are met, the default label `@example/core` is applied. The submission was correct, confirming that this file belongs to the `@example/core` team. 

**Skill:**  
The default label `@example/core` is used when none of the conditions (a-f) are satisfied. No evidence rules out other teams in this case, leaving `@example/core` as the confirmed ownership. Alternative explanations (e.g., indirect matches in deeper directories) are not supported by the path structure.
</trajectory_skill>

<trajectory_skill id="H19">


The file path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` is evaluated as follows:

1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. The path starts with `sdk/tests/`, but the next directory is `orders`, not `payments`. **Fails**.
2. **Condition b**: The path starts with `sdk/tests/`. **True**. This matches the second condition, so the team is determined by this rule.
3. **Condition c/d/e**: Not applicable since condition b is already true.

**Conclusion**: The correct team is `@example/quality` (as per condition b). The submitted label `@example/payments` was incorrect. 

**Skill**:  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the feedback ruling out `@example/payments`. The remaining possible teams are `@example/core` or `@example/sdk-tooling`, but the conditions do not apply to them. The evidence rules out `@example/payments` but does not confirm other teams. 

**Instance-specific guidance**:  
- Always check condition b first.  
- If condition b is true, use `@example/quality`.  
- If condition b is false, evaluate c/d/e or f (filename ends with `.py`).  
- The current path does not meet c/d/e or f.
</trajectory_skill>

<trajectory_skill id="H20">


The file path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (the path starts with `sdk/tests/`), which maps to the team `@example/quality`. The submission `@example/sdk-tooling` was incorrect because the path explicitly begins with `sdk/tests/`, triggering condition b directly. 

**Skill Induction:**  
The path starting with `sdk/tests/` always maps to `@example/quality`, regardless of other conditions. This is confirmed by the feedback, which invalidates the submission `@example/sdk-tooling` for this case. The presence of `generated` or other directories (c, d, e) does not override condition b when it is met.  

**Instance-Specific Guidance:**  
- **Condition b** (path starts with `sdk/tests/`) takes precedence over other conditions.  
- The filename ending in `.py` (condition f) is irrelevant here.  
- **Unresolved alternative:** If the path were `sdk/tests/payments/...`, condition a would override, but this case is governed by condition b.  

**Final Answer:** `@example/quality`
</trajectory_skill>