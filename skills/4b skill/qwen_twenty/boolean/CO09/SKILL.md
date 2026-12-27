<trajectory_skill id="H01">


The file path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` satisfies **condition a** because the directory immediately after `sdk/tests/` is `payments`. This directly maps to the team `@example/payments`. 

**Skill:**  
If a file path starts with `sdk/tests/payments/`, the team is `@example/payments`.  
**Unresolved alternative:** If the path includes `generated`, `v2`, or `models` directories, further checks (conditions c, d, e) may override, but in this case, condition a takes precedence.  
**Supporting trajectory:** H01.
</trajectory_skill>

<trajectory_skill id="H02">


The correct team for the file path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` is determined by evaluating the conditions in order. 

**Analysis:**
- **Condition a**: The directory immediately after `sdk/tests/` is `payments` (satisfied). This would map to `@example/payments`. However, the correct label was `@example/core`, indicating this condition was not the first true one.
- **Condition b**: The path starts with `sdk/tests/` (also satisfied). This would imply a different team, but the correct label still does not align.
- **Condition c**: No directory component is `generated` (not satisfied).
- **Default**: Since conditions a and b are satisfied, the default is not applied. However, the feedback confirms `@example/core` as correct, suggesting the conditions may prioritize other factors (e.g., filename or other rules not explicitly outlined).

**Skill Induction:**
- **Observed Pattern**: The correct label `@example/core` was given despite conditions a and b being satisfied, indicating that the default or other unlisted conditions may override the primary rules.
- **Unresolved Alternatives**: The conditions' hierarchy may not be strictly followed, or the default could be influenced by factors like file extension (`.test.ts`), which is not explicitly covered in the provided rules.
- **Instance-Specific Guidance**: Prioritize the default team (`@example/core`) when conditions a, b, or c are ambiguously satisfied, especially in cases where the filename or other unlisted factors (e.g., `test.ts`) might influence the outcome.

**Final Answer:**
`@example/core` is the correct team for this file path.
</trajectory_skill>

<trajectory_skill id="H03">


The file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. 

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the feedback ruling out `@example/payments` for this path.  

**Unresolved Alternative:**  
If the path contains `generated`, `v2`, or `models` directories (even at deeper levels), it could override condition b, but this path only triggers condition b.  

**Instance-Specific Guidance:**  
Always check condition b first. If true, use `@example/quality`. If not, check for `generated`, `v2`, or `models` directories.
</trajectory_skill>

<trajectory_skill id="H04">


The correct team for the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` is determined by condition **a**, which checks if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. The path starts with `sdk/tests/payments/`, satisfying this condition. Since **a** is the first valid condition, the team is `@example/payments`.

**Skill:**  
If a file path starts with `sdk/tests/payments/`, the team is `@example/payments`. This is confirmed by the correct feedback for the observation.  

**Unresolved Alternatives:**  
- If the path contains `generated/`, `v2/`, or `models/` directories, those conditions might override, but they are not triggered here.  
- The filename ending in `.py` (condition f) is irrelevant here since condition **a** already applies.  

**Instance-Specific Guidance:**  
Prioritize condition **a** when the path includes `payments` immediately after `sdk/tests/`. This path explicitly meets **a**, making `@example/payments` the correct label.
</trajectory_skill>

<trajectory_skill id="H05">


The path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` meets condition **d** (a directory component is exactly `v2`). Since none of the first three conditions (a, b, c) are true, the default is applied. The presence of `v2` in the path suggests it belongs to the **core** SDK infrastructure, as `v2` is a versioned directory often used for stable, foundational modules. The filename ending in `.py` (condition f) is irrelevant here. The correct team is **@example/core**.

**Skill:**  
If a file path contains a directory named `v2` (or any versioned directory) in `sdk/src/`, it belongs to `@example/core`.  
**Unresolved Alternative:**  
If the `v2` directory is part of a specific module (e.g., `payments`), the team might be `@example/payments`, but the immediate parent directory (`orders`) does not match `payments`.  
**Instance-Specific Guidance:**  
Prioritize `v2`-based directories in `sdk/src/` for `@example/core` unless explicitly tied to `payments` via `sdk/src/payments/`.
</trajectory_skill>

<trajectory_skill id="H06">


The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is determined by the presence of the `generated` directory component (condition **c**). This matches the rule that if a directory component is `generated`, the team is `@example/sdk-tooling`. 

**Skill Induction:**  
When a file path contains a directory named `generated` (regardless of depth), the team is `@example/sdk-tooling`. This is supported by the example where `generated` directly precedes the filename, leading to the correct label. 

**Unresolved Alternatives:**  
- If `generated` appears in a nested directory (e.g., `sdk/src/generated/models/...`), the same rule applies.  
- If no `generated`, `v2`, or `models` directories are present, the default team (`@example/core`) would apply, but this case does not require it.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated` as the first matching condition. If `generated` is present, the team is `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H07">


The correct team for the file path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is determined by the conditions outlined. The path starts with `sdk/tests/`, which satisfies **condition b**, directly mapping to the label `@example/quality`. 

### Skill Induction:
- **Observed Rule**: If the path begins with `sdk/tests/`, the team is `@example/quality`.  
- **Evidence**: The provided example (`H07`) confirms this, as the path starts with `sdk/tests/` and the correct label was `@example/quality`.  
- **Unresolved Alternatives**: If the path starts with `sdk/src/payments/` or contains `generated`, `v2`, or `models` directories, those conditions would override, but they are not triggered here.  
- **Instance-Specific Guidance**: Always prioritize **condition b** (path starts with `sdk/tests/`) over other conditions unless overridden by deeper directory matches (e.g., `generated`, `v2`, or `models`).  

**Skill**:  
If the file path starts with `sdk/tests/`, assign the team `@example/quality`. Otherwise, evaluate deeper directories for `generated`, `v2`, or `models` (if applicable).
</trajectory_skill>

<trajectory_skill id="H08">


The file path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the team `@example/payments`. 

**Key deductions**:
- The path starts with `sdk/tests/`, satisfying **condition a** (the directory after `sdk/tests/` is `payments`).
- The team is determined by **condition a**, overriding other conditions (e.g., `generated`, `v2`, or `models`).
- The submitted label `@example/quality` is incorrect, confirming the correct team is `@example/payments`.

**Skill**:  
If a file path starts with `sdk/tests/` and the next directory is `payments`, the team is `@example/payments`.  
**Unresolved alternative**: If the path starts with `sdk/src/` and includes `payments`, the team could also be `@example/payments` (but this case does not apply here).  

**Instance-specific guidance**: Always prioritize **condition a** when the path begins with `sdk/tests/` and the next directory is `payments`.
</trajectory_skill>

<trajectory_skill id="H09">


The path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` fails all three conditions (a, b, c) and defaults to the fourth option. The filename ends with `.py`, but this is not part of the conditions. The directory structure under `sdk/src/orders/` does not match any specific module (e.g., `payments`), and the file is not in a `generated`, `v2`, or `models` directory. The default is determined by the file's placement in the SDK's source directory, which aligns with the core SDK team. 

**Skill:**  
The team is determined by the file's directory structure. If the path does not match `payments`, `generated`, `v2`, or `models`, the default is `@example/core`.  

**Unresolved Alternative:**  
The file's `.py` extension could hint at `sdk-tooling`, but the default logic prioritizes directory structure over file type. This suggests that the core team owns files in `sdk/src/` unless explicitly marked by other conditions.  

**Label:** `@example/core`
</trajectory_skill>

<trajectory_skill id="H10">


The path `sdk/src/orders/v1/generated/models/dispatch.py` satisfies **condition c** (a directory component is `generated`) and **condition e** (a directory component is `models`). However, conditions are evaluated in order, so **condition c** is checked first and takes precedence. 

**Key deductions:**
- **Condition c** is true (`generated` is a directory component), so the team is determined by this condition.
- The `generated` directory is typically associated with code generation tools, which fall under `@example/sdk-tooling`.
- The filename ends with `.py` (condition f), but this does not override the team determination from condition c.

**Feedback analysis:**  
The submitted label `@example/core` was incorrect. The correct team is determined by **condition c**, which maps to `@example/sdk-tooling`.

**Skill:**  
If a file path contains a `generated` directory component, the team is `@example/sdk-tooling`. If no such condition is met, check for `models` (condition e) or other rules. Unresolved alternatives include whether `generated` could belong to `@example/core` or `@example/quality`, but evidence rules out these options. 

**Instance-specific guidance:**  
Prioritize `generated` over `models` in team determination. Always check condition c first.
</trajectory_skill>

<trajectory_skill id="H11">


The correct team for the file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` is determined by the conditions outlined in the task. 

**Analysis:**
1. **Condition b** is satisfied because the path starts with `sdk/tests/`.
2. According to the rules, if condition b is true, the team is `@example/quality`.

The submitted label `@example/payments` was incorrect, confirming that the correct team is `@example/quality`.

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. This is the first true condition in the ordered checks. Unresolved alternatives include cases where multiple conditions might apply, but the example provided clearly satisfies condition b. 

**Instance-specific guidance:**  
Always check condition b first. If the path starts with `sdk/tests/`, the team is `@example/quality`. No further conditions apply in this case.
</trajectory_skill>

<trajectory_skill id="H12">


The correct team for the file path `sdk/tests/orders/v2/custom/models/test_dispatch.py` is determined by evaluating the conditions in order. 

1. **Condition a**: The directory after `sdk/src/` or `sdk/tests/` is `payments`. The path starts with `sdk/tests/`, but the next directory is `orders`, not `payments`. This condition is **false**.
2. **Condition b**: The path starts with `sdk/tests/`. This is **true**, so the team is `@example/quality`.

The submitted label `@example/core` is incorrect. The correct team is `@example/quality`.

**Skill**: If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the feedback, which invalidates the submission `@example/core`. The conditions are evaluated in order, and condition b takes precedence here. 

**Unresolved Alternative**: If the path contains `generated`, `v2`, or `models` directories at any depth, but the path starts with `sdk/tests/`, the team remains `@example/quality`. No conflicting conditions apply here.
</trajectory_skill>

<trajectory_skill id="H13">


The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`), making the team `@example/payments`. This is confirmed by the correct feedback.

### Skill Induction:
**Observation:** When the path starts with `sdk/src/payments/`, the team is `@example/payments`.  
**Unresolved Alternatives:** If the path contains `generated`, `v2`, or `models` directories (e.g., `sdk/src/payments/v2/models/...`), the team might be determined by other conditions (e.g., `@example/core` or `@example/sdk-tooling`), but this requires further examples.  

**Skill:**  
If the path starts with `sdk/src/payments/`, the team is `@example/payments`.  
**Instance-Specific Guidance:** Check for `sdk/src/payments/` as the immediate parent directory first. If not, evaluate `generated`, `v2`, or `models` components for other teams.
</trajectory_skill>

<trajectory_skill id="H14">


The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` starts with `sdk/tests/`, satisfying **condition b**, which directly maps to the team `@example/quality`. This is confirmed by the correct feedback. 

**Skill:**  
If the path begins with `sdk/tests/`, the team is `@example/quality`. This is the first valid condition in the hierarchy, overriding other potential matches like `generated` (c) or `models` (e). 

**Unresolved Alternative:**  
If the path were in `sdk/src/payments/`, condition a would apply, but since this path is in `sdk/tests/`, condition b is definitive. No other conditions (c, d, e, f) override this in this case. 

**Instance-Specific Guidance:**  
Always check condition b first for paths starting with `sdk/tests/`. The presence of `generated` or `models` does not alter the team assignment here.
</trajectory_skill>

<trajectory_skill id="H15">


The path `sdk/src/orders/v1/custom/models/dispatch.py` satisfies **condition e** (a directory component is `models`). However, the submitted label `@example/payments` was incorrect. 

**Analysis:**
- **Condition a** fails because the directory after `sdk/src/` is `orders`, not `payments`.
- **Condition b** fails because the path does not start with `sdk/tests/`.
- **Condition c** and **d** fail due to no `generated` or `v2` directories.
- **Condition e** is true (`models` is present), but the team mapping for `models` is ambiguous. Since the submitted label was incorrect, the correct team must be one of the other options: `@example/quality`, `@example/sdk-tooling`, or `@example/core`.

**Skill:**
The presence of `models` in the path (condition e) does not definitively map to a team unless additional context is provided. The correct team must be determined by other factors (e.g., module structure, file purpose), which are not explicitly defined in the task rules. This leaves unresolved alternatives, as the evidence does not conclusively assign the team to any specific label beyond the default. 

**Instance-specific guidance:**  
- If `models` is part of a core module (e.g., shared across multiple teams), prioritize `@example/core`.  
- If `models` are specific to quality or tooling, select `@example/quality` or `@example/sdk-tooling`, respectively.  
- The feedback rules out `@example/payments` but leaves other options untested.
</trajectory_skill>

<trajectory_skill id="H16">


The file path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`), which directly maps to the team `@example/payments`. 

**Key observations**:  
- The path starts with `sdk/src/payments/`, triggering condition **a** (module = `payments`).  
- Other conditions (e.g., `generated` in **c**, `v2` in **d**) are true but are irrelevant since **a** is prioritized.  
- The filename ends with `.ts` (not `.py`), so **f** is false.  

**Skill**:  
If a file path begins with `sdk/src/payments/` (regardless of deeper directories), the team is `@example/payments`.  
Unresolved alternative: If the path includes `generated` or `v2` directories, does that ever override condition **a**? (No evidence in this case.)  

**Instance-specific guidance**: Always prioritize condition **a** over other conditions when applicable.
</trajectory_skill>

<trajectory_skill id="H17">


The correct team for the file path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` is determined by evaluating the conditions in order. The path starts with `sdk/tests/` (condition b), and contains directories `v2` (d) and `generated` (c), satisfying the combined condition of `b AND (c OR d OR e)`. This matches the second condition, leading to the team `@example/sdk-tooling`. 

**Skill:**  
The team is determined by checking if the path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`. If true, the team is `@example/sdk-tooling`. Otherwise, the default is used.  

**Instance-specific guidance:**  
- **Condition b** (path starts with `sdk/tests/`) is critical for this case.  
- **Directories `v2` or `generated`** in the path trigger the second condition, overriding the default.  
- **Filename ending in `.py`** (condition f) is irrelevant here.  

**Unresolved alternatives:**  
- If the path had no `generated`, `v2`, or `models` directories, the default `@example/core` would apply.  
- The presence of `v2` or `generated` is sufficient to trigger the second condition.
</trajectory_skill>

<trajectory_skill id="H18">


The file path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This takes precedence over other conditions, as per the evaluation order. The correct team is `@example/payments`. 

**Skill Induction:**  
The path's structure under `sdk/tests/payments/` (immediately after `sdk/tests/`) unambiguously maps to `@example/payments`. However, the submission of `@example/sdk-tooling` was incorrect, indicating a possible misinterpretation of the directory hierarchy. The evidence rules out `@example/sdk-tooling` and confirms `@example/payments` as the correct label. 

**Instance-Specific Guidance:**  
- **Condition a** (payments directory after `sdk/src/` or `sdk/tests/`) is the first priority.  
- **Condition b** (path starts with `sdk/tests/`) is redundant if `a` is true.  
- **Conditions c/d/e** (generated, v2, models) are secondary and only apply if `a` or `b` is false.  

**Unresolved Alternative:**  
If the path were `sdk/tests/generated/models/test.py`, it would satisfy both `c` and `e`, but `a` (payments) would still take precedence if applicable.
</trajectory_skill>

<trajectory_skill id="H19">


The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by the third condition: the presence of a directory component `v2` or `models`. Since both `v2` and `models` are present in the path, the team is `@example/core`. 

**Skill:**  
If the file path contains a directory component `v2` or `models`, the team is `@example/core`. If none of the conditions (payments, tests, generated, v2, models) are met, the default team is `@example/sdk-tooling`. 

**Instance-specific guidance:**  
- The presence of `v2` or `models` in the path directly maps to `@example/core`.  
- The default team (`@example/sdk-tooling`) applies only when none of the specific conditions are met.  
- Unresolved alternatives: If both `v2` and `models` are present, the team is still `@example/core`, as the condition is satisfied by either.
</trajectory_skill>

<trajectory_skill id="H20">


The file path `sdk/src/payments/v2/generated/models/refund.py` satisfies condition **a**, which states that the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This directly maps to the team `@example/payments`. 

**Key deductions**:
- **Condition a** is true because the path starts with `sdk/src/payments/`.
- The first true condition in the ordered evaluation (a → b → c → ...) determines the team.
- The submitted label `@example/quality` is incorrect, confirming the correct team is `@example/payments`.

**Skill**:  
If a file path starts with `sdk/src/payments/`, the team is `@example/payments`. This is confirmed by the first condition (a) being satisfied. Other conditions (e.g., `generated`, `v2`, `models`, or `.py`) do not override this in the ordered evaluation.  

**Unresolved alternative**:  
If the path were in `sdk/tests/` or contained `generated`/`v2`/`models` at deeper levels, additional conditions might apply, but in this case, **a** is the first valid condition.
</trajectory_skill>