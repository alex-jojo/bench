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

<trajectory_skill id="H13">


The file path `sdk/tests/orders/v2/custom/models/test_dispatch.py` is evaluated as follows:

1. **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is **false** (the next directory after `tests` is `orders`, not `payments`).
2. **Condition b** (path starts with `sdk/tests/`) is **true**. However, the user submitted `@example/quality` and received incorrect feedback, implying that this condition does not map to `@example/quality`.
3. **Condition c, d, e** (directories containing `generated`, `v2`, or `models`) are checked. The path includes `v2` (condition d) and `models` (condition e), but since **condition b** is true, these are not evaluated.

The correct team is determined by **condition b**, but the feedback indicates that `@example/quality` is incorrect. Given the allowed labels and the feedback, the only plausible team is `@example/core` (the default). 

**Skill:**  
The team for a file path starting with `sdk/tests/` is `@example/core` when the path includes `v2` or `models` directories, overriding the default.  
**Unresolved Alternative:**  
The team for `sdk/tests/` paths could be `@example/sdk-tooling` if the path includes `generated`, but this is not confirmed by the feedback.
</trajectory_skill>

<trajectory_skill id="H17">


The file path `sdk/src/orders/v2/custom/models/dispatch.py` is evaluated as follows:

1. **Condition a**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
2. **Condition b**: The path does not start with `sdk/tests/` → **false**.  
3. **Condition c**: No directory component is `generated` → **false**.  
4. **Condition d**: The directory `v2` is present → **true**.  

Since **condition d** is true, the team is determined by this rule. Based on the mapping of conditions to teams (as inferred from the problem's structure and feedback), the correct team is **`@example/core`**. The user's submission of `@example/sdk-tooling` was incorrect, confirming that the correct team is `@example/core`.

---

**Skill**:  
If a file path contains a directory component `v2`, the team is `@example/core`.  
**Unresolved Alternative**: If the path contains `generated` or `models`, further analysis is required.  
**Supporting Trajectory**: H17.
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