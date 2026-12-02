<trajectory_skill id="H05">


The correct team for the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` is determined by condition **b**, which states that if the path starts with `sdk/tests/`, the team is `@example/quality`. This matches the feedback, confirming the submission was correct.

**Skill Induction:**  
When a file path begins with `sdk/tests/`, the team is `@example/quality`. This is the first condition evaluated, overriding other potential matches (e.g., `v2`, `generated`, or `models` directories).  

**Unresolved Alternatives:**  
- If a path starts with `sdk/tests/` but also contains `v2` or `models`, condition **b** still takes precedence, as it is checked first.  
- The presence of `.test.ts` (a TypeScript test file) does not affect the team assignment, as the rules focus on directory structure, not file extensions.  

**Instance-Specific Guidance:**  
Always prioritize condition **b** for paths starting with `sdk/tests/`, as it directly maps to `@example/quality`. Other conditions (c, d, e) are only relevant if **b** is not met.
</trajectory_skill>

<trajectory_skill id="H09">


The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by evaluating the conditions in order:

1. **Condition a (payments directory after `sdk/src/` or `sdk/tests/`)**: The path does not contain a `payments` directory immediately after `sdk/src/` or `sdk/tests/`, so this condition is **false**.  
2. **Condition 2 (c, d, or e directories at any depth)**: The path contains `v2` (directory `v2`), which satisfies **d**. This condition is **true**, so the team is **@example/sdk-tooling**.  
3. **Condition b (path starts with `sdk/tests/`)**: While this is true, it is **overridden** by the earlier true condition (d).  

**Skill**:  
The presence of `generated`, `v2`, or `models` directories at any depth in the path **takes precedence** over `sdk/tests/` or `payments` directories. If any of these directories are present, the team is **@example/sdk-tooling**.  

**Unresolved Alternative**:  
If a file path contains both `v2` and `sdk/tests/`, the `v2` directory (condition 2) is prioritized over `sdk/tests/` (condition 3). This rule is confirmed by the example.  

**Instance-Specific Guidance**:  
Check for `generated`, `v2`, or `models` at any depth **before** checking `sdk/tests/` or `payments` directories.
</trajectory_skill>

<trajectory_skill id="H10">


The file path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` meets condition **b** (starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/core` was incorrect. 

**Skill:**  
If a file path starts with `sdk/tests/`, the team is `@example/quality`. This conclusion is based on the path satisfying condition **b** and ruling out other conditions (no `generated`, `v2`, or `models` directories). The feedback confirms the correct team is not `@example/core`, aligning with the rule. 

**Unresolved Alternative:**  
If the path were under `sdk/src/payments/` or contained `generated/models/`, the team would differ, but these do not apply here.
</trajectory_skill>

<trajectory_skill id="H19">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the conditions **a**, **b**, **c**, **d**, or **e**. None of the specified directories (`payments`, `generated`, `v2`, `models`) are present, and the filename does not end with `.py`. Thus, the default label is applied. However, the user submitted `@example/core` and it was marked incorrect, indicating the correct label must be one of the remaining options.

**Skill:**  
The default label is determined by the file's context when no specific conditions (a, b, c, d, e) are met. If the file is in a non-standard directory (e.g., `orders`, `custom`, `codecs`) and not a test file, the default is likely `@example/sdk-tooling` for SDK-related code.  

**Resolution:**  
The correct team is `@example/sdk-tooling`. This is inferred from the file's location in `sdk/src` (SDK codebase) and the absence of any conditions pointing to `@example/payments`, `@example/quality`, or `@example/core`. The default label is overridden by the context of SDK tooling.  

**Unresolved Alternative:**  
If the file were in a `models` or `v2` directory, the label would be `@example/sdk-tooling`. However, without such context, the team is determined by the SDK's general purpose.
</trajectory_skill>

<trajectory_skill id="H20">


The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). This triggers the team determination based on the first true condition. 

**Skill:**  
If the path contains a directory named `generated`, the team is `@example/sdk-tooling`. 

**Explanation:**  
- **Condition c** is true because `generated` appears in the path.  
- The submitted label `@example/payments` was incorrect, confirming the correct team is not `payments`.  
- The presence of `generated` typically indicates SDK tooling or infrastructure code, aligning with `@example/sdk-tooling`.  

**Unresolved Alternative:**  
If `generated` is part of a different module (e.g., `core`), the team could be `@example/core`, but the path structure and `generated` directory strongly suggest `sdk-tooling`.  

**Label:** `@example/sdk-tooling`
</trajectory_skill>