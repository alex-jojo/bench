<trajectory_skill id="H03">


The file path `sdk/src/orders/v2/generated/models/dispatch.py` satisfies condition **c** (a directory component is exactly `generated`). Since conditions **a** and **b** are false, the first true condition is **c**, which maps to the team `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, confirming that the correct team is determined by condition **c**.

**Skill:**  
If a file path contains the directory `generated` at any depth, the team is `@example/sdk-tooling`. This conclusion is based on the conditions and feedback provided, with no evidence ruling out other possibilities.  

**Instance-specific guidance:**  
- **Condition c** (presence of `generated`) directly determines the team.  
- **Unresolved alternatives:** The mapping of other conditions (e.g., `payments`, `core`) remains untested without further data.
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

<trajectory_skill id="H18">


The correct team for the file path `sdk/src/orders/v2/generated/models/dispatch.ts` is determined by the presence of the `models` directory (`e`). The conditions are evaluated in order: 

1. **a** (payments directory after `sdk/src/` or `sdk/tests/`) is false.  
2. **e** (models directory) is true, so the team is set to `@example/core`.  

The presence of `generated` (c) and `v2` (d) does not override this, as the conditions are checked in sequence. The filename ends with `.ts`, which does not trigger condition **f**.  

**Skill:**  
The team is determined by the first matching condition: if `models` (e) is present, the team is `@example/core`. If `generated` (c) is present, the team is `@example/quality`. If `v2` (d) is present, the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core` if `models` is present.  

**Instance-specific guidance:**  
- `models` (e) takes precedence over `generated` (c) and `v2` (d) when both are present.  
- The filename extension (`.ts` vs. `.py`) does not affect the team determination.  
- The presence of `generated` (c) does not override `models` (e) in this case.  

**Unresolved alternative:**  
If the path includes both `generated` (c) and `models` (e), the team is still `@example/core` due to the priority of `e`. This suggests that `models` (e) is the primary condition for this team.
</trajectory_skill>

<trajectory_skill id="H20">


The file path `sdk/src/orders/v1/custom/models/dispatch.py` satisfies **condition e** (a directory component is exactly `models`). This directly maps to the team `@example/payments` based on the rules. 

**Key deductions:**
- The path includes the directory `models` (condition e is true).
- No higher-priority conditions (a, b, c, d) are met.
- The correct team is `@example/payments`.

**Skill:**  
If a file path contains a directory named `models` (regardless of its position), the team is `@example/payments`. This is the first valid condition in the hierarchy.  

**Unresolved alternative:**  
If `models` appears in a non-standard location (e.g., nested under `generated`), the rules might conflict, but the problem specifies that `models` alone triggers the team.  

**Instance-specific guidance:**  
Always check for `models` as the first condition when `payments` is the module.
</trajectory_skill>