<trajectory_skill id="H06">


The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). This triggers the team `@example/sdk-tooling`, as the presence of `generated` in the directory structure indicates the file belongs to the SDK tooling module. 

**Skill:**  
If a file path contains a directory named `generated`, it belongs to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect because the `generated` directory explicitly maps to the SDK tooling team.  

**Unresolved Alternative:**  
If the `generated` directory is nested deeper (e.g., `sdk/src/orders/v1/generated/models/`), it still satisfies condition c, but the presence of `models` might conflict with condition e (if applicable). However, the current path only satisfies condition c.  

**Instance-Specific Guidance:**  
Prioritize condition c (generated) over other conditions unless `v2` or `models` are explicitly present. The default team (`@example/core`) applies only when none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H07">


The correct team ownership for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by the presence of the directory `v2` in the path. According to the conditions, if any directory component is exactly `v2`, the team is assigned to `@example/quality`. This matches the correct feedback provided for the observation.

**Skill:**  
If the file path contains a directory named `v2` at any depth, the team is `@example/quality`. If the directory after `sdk/src/` is `payments`, the team is `@example/payments`. If any directory is `models`, the team is `@example/sdk-tooling`. Otherwise, the default team is `@example/core`.

**Instance-Specific Guidance:**  
- The presence of `v2` in the path directly maps to `@example/quality`.  
- The absence of `payments`, `generated`, or `models` in the path means the default team (`@example/core`) is used.  

**Unresolved Alternatives:**  
- If `v2` and `models` both appear in the path, the priority is determined by the order of conditions (i.e., `v2` takes precedence over `models`).  
- The default team (`@example/core`) is only used when none of the specific conditions (`a`, `d`, `e`) are met.  

This skill is derived from the example provided and aligns with the feedback mechanism described.
</trajectory_skill>

<trajectory_skill id="H12">


The correct team for the file path `sdk/src/orders/v1/custom/models/dispatch.ts` is determined by the presence of the `models` directory (condition e), which maps to `@example/quality`. 

**Skill Induction:**  
The example shows that when a file path contains a directory named `models`, the team is `@example/quality`. This is the first true condition (e) in the hierarchy, overriding other potential conditions (a, b, c, d, f). The team is determined by the first matching condition in the order: a → b → c/d/e → f (default). 

**Unresolved Alternatives:**  
- If `models` is not present but `generated`, `v2`, or `v1` is present, the team might be `@example/sdk-tooling` or `@example/core`, depending on the exact condition.  
- The filename ending in `.py` (condition f) is not relevant here, as the file ends in `.ts`.  

**Instance-Specific Guidance:**  
- Check for `models` directories in the path to assign `@example/quality`.  
- If `generated`, `v2`, or `v1` is present, further analysis is needed to determine the team.  
- The default team (`@example/core`) applies only if none of the conditions are met.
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