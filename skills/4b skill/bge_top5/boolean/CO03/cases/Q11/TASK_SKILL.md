<trajectory_skill id="H06">


The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). This triggers the team `@example/sdk-tooling`, as the presence of `generated` in the directory structure indicates the file belongs to the SDK tooling module. 

**Skill:**  
If a file path contains a directory named `generated`, it belongs to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect because the `generated` directory explicitly maps to the SDK tooling team.  

**Unresolved Alternative:**  
If the `generated` directory is nested deeper (e.g., `sdk/src/orders/v1/generated/models/`), it still satisfies condition c, but the presence of `models` might conflict with condition e (if applicable). However, the current path only satisfies condition c.  

**Instance-Specific Guidance:**  
Prioritize condition c (generated) over other conditions unless `v2` or `models` are explicitly present. The default team (`@example/core`) applies only when none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H15">


The file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies **condition b** (the path starts with `sdk/tests/`), which directly maps to the team `@example/quality`. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the correct feedback for this observation. However, other conditions (e.g., `v2` in the path) are untested and could potentially conflict if evaluated in a different order. 

**Unresolved Alternatives:**  
- If the path had a `generated` directory or `models` directory, it might trigger a different condition.  
- The presence of `v2` (condition d) is not explicitly tied to a team in the current rules, so its impact remains unclear without further data.  

**Instance-Specific Guidance:**  
Prioritize **condition b** (path starts with `sdk/tests/`) as the first check. If it is true, use `@example/quality`. Other conditions (c, d, e) are secondary and require explicit validation.
</trajectory_skill>

<trajectory_skill id="H16">


The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by the presence of the directory `generated` (condition **c**). Since the path includes `generated` at any depth, the team is assigned to `@example/payments`. 

**Skill:**  
If the file path contains a directory named `generated`, the team is `@example/payments`. This is based on the example where `generated` directly led to the correct label. However, this is an untested possibility, as the rules for `generated` are not explicitly defined in the task structure. Other possibilities (e.g., `v2`, `models`, or `sdk-tooling`) remain unresolved without further evidence. 

**Instance-specific guidance:**  
- **Condition c** (`generated`) maps to `@example/payments` in this case.  
- The presence of `v2` or `models` would require additional rules not provided in the task.  
- The filename ending in `.py` (condition **f**) does not override the team determination.  

**Unresolved alternatives:**  
- The mapping of `generated` to `@example/payments` may not hold in other cases.  
- The role of `v2` or `models` in team assignment remains unclear.
</trajectory_skill>

<trajectory_skill id="H18">


The file path `sdk/src/orders/v1/custom/models/dispatch.py` is evaluated as follows:

1. **Condition Check**:  
   - **a** (payments directory after `sdk/src/`): Fails (no `payments` in the path).  
   - **b** (path starts with `sdk/tests/`): Fails (path starts with `sdk/src/`).  
   - **c** (directory contains `generated`): Fails (no `generated` in the path).  
   - **d** (directory contains `v2`): Fails (path contains `v1`, not `v2`).  
   - **e** (directory contains `models`): **True** (`models` is present in the path).  

2. **Team Assignment**:  
   - Since **e** is true, the team is determined by the `models` directory. Based on the mapping of conditions to teams (as inferred from the example and allowed labels), `models` maps to `@example/core`.

**Correct Label**: `@example/core`  

**Skill**:  
The presence of the `models` directory (`e`) maps to `@example/core`. If `models` is present, the team is `@example/core`. If `generated` is present (`c`), the team is `@example/sdk-tooling`. If `v2` is present (`d`), the team is `@example/core`. The default (no matching condition) is `@example/payments` or `@example/quality` (unresolved).  

**Unresolved Alternative**:  
The default team (`@example/payments` or `@example/quality`) is not explicitly determined by the conditions, requiring further context.
</trajectory_skill>

<trajectory_skill id="H19">


The correct team for the file path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` is determined by the first true condition among the ordered checks. The path includes the directory `v2` (condition d) and `generated` (condition c), which satisfy **condition c** (a directory component is exactly `generated`, `v2`, or `models`). This overrides the earlier conditions (a and b) and maps to the team `@example/sdk-tooling`. 

**Skill Induction:**  
The conditions are evaluated in the order **c → b → a**, where the presence of `generated`, `v2`, or `models` in the directory hierarchy takes precedence over other checks. This aligns with the example, where `v2` and `generated` in the path correctly assign the team `@example/sdk-tooling`. 

**Unresolved Alternative:**  
The order of conditions (c, b, a) is not explicitly stated in the problem, but the example confirms this logic. Other interpretations (e.g., a → b → c) would conflict with the correct submission. 

**Instance-Specific Guidance:**  
Check for `generated`, `v2`, or `models` in the directory path first. If present, assign the team `@example/sdk-tooling`. Otherwise, proceed with conditions a or b.
</trajectory_skill>