<trajectory_skill id="H02">


The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is evaluated as follows:

1. **Condition a**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
2. **Condition b**: The path does not start with `sdk/tests/` → **false**.  
3. **Condition c**: The directory `generated` appears in the path → **true**.  

Since condition **c** is true, the team is determined by the default for condition **c**, which maps to `@example/sdk-tooling`.  

**Skill**:  
The presence of a `generated` directory in the path (regardless of depth) assigns the team to `@example/sdk-tooling`. This rules out `@example/payments` and other teams. The correct label for this path is `@example/sdk-tooling`.  

**Unresolved Alternative**:  
If a file contains both `generated` and `payments` directories (e.g., `sdk/src/payments/generated/...`), the priority of conditions might conflict. However, the current path only satisfies condition **c**, so no further ambiguity exists here.  

**Instance-Specific Guidance**:  
Always check for `generated` directories in the path when evaluating team ownership, as it overrides earlier conditions.
</trajectory_skill>

<trajectory_skill id="H04">


The file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` meets **condition b** (path starts with `sdk/tests/`), which takes precedence over other conditions. This maps to the team `@example/quality`. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains `generated`, `v2`, or `models` directories, the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core`.  

**Unresolved Alternative:**  
The presence of `v2` in the path could also trigger condition d, but condition b is checked first, so it overrides. This suggests that `sdk/tests/` paths are explicitly assigned to `@example/quality`, regardless of other directories.
</trajectory_skill>

<trajectory_skill id="H05">


The correct team for the file path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` is determined by the presence of the `v2` directory component, which satisfies condition **d** (a directory component is exactly `v2`). This matches the team `@example/payments`, as the `v2` directory is part of the payments module in the repository structure. 

**Skill Induction:**  
The presence of the `v2` directory component in the path triggers the team `@example/payments`. This is confirmed by the example where the correct label is `@example/payments` despite the path not directly containing `payments` in the immediate directory after `sdk/src/`. The `v2` directory is associated with the payments module, leading to the correct team assignment. 

**Instance-Specific Guidance:**  
- **Condition d** (directory component is `v2`) maps to `@example/payments`.  
- **Unresolved Alternative:** The association between `v2` and `payments` is inferred but not explicitly stated in the rules. Further examples would clarify if `v2` consistently maps to `payments` or if other conditions override this.  

**Final Answer:**  
`@example/payments` is correct due to the `v2` directory component satisfying condition **d**.
</trajectory_skill>

<trajectory_skill id="H08">


The correct team for the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` is determined by the presence of the `models` directory component (condition e), which maps to `@example/core`. 

**Skill Induction:**  
The path includes the directory `models`, satisfying condition e. This directly assigns the team `@example/core`. The presence of `models` in the directory structure overrides other conditions (a, b) in this case. 

**Unresolved Alternatives:**  
- If the path had `generated` or `v2` directories, condition c or d would take precedence.  
- If the path started with `sdk/src/payments/`, condition a would apply.  
- The default team `@example/sdk-tooling` is only used if none of the conditions are met.  

**Instance-Specific Guidance:**  
Check for the presence of `models` in the directory path to assign `@example/core`. Other conditions (a, b) are less likely to apply in this context.
</trajectory_skill>

<trajectory_skill id="H12">


The correct team for the file path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` is determined by the presence of the `v2` directory component (condition d). Since `v2` is explicitly in the path, condition d is satisfied, leading to the team `@example/payments`. 

**Skill:**  
If a directory component is exactly `v2`, the team is `@example/payments`.  
**Unresolved Alternative:**  
If the path contains `generated` (condition c) or `models` (condition e), the team could be `@example/sdk-tooling` or `@example/core`, respectively, but the first true condition (in order) is prioritized.  
**Instance-Specific Guidance:**  
Check for `v2` in the path first; if present, assign to `@example/payments`.
</trajectory_skill>