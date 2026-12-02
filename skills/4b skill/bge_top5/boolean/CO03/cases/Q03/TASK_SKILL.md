<trajectory_skill id="H05">


The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` satisfies **condition e** (a directory component is exactly `models`). This overrides the initial assumption that the path starts with `sdk/tests/` (condition b). The presence of `models` in the directory hierarchy triggers the team mapping for `e`, which maps to `@example/core`. 

**Skill:**  
If a file path contains a directory named `models` (regardless of depth), the team is `@example/core`. If the path starts with `sdk/tests/` but also contains `models`, `@example/core` takes precedence over `@example/quality`.  

**Instance-specific guidance:**  
- **Condition e** (`models`) overrides condition b (`sdk/tests/`) when both are true.  
- The presence of `models` in the path is the key determinant here, even if the file ends with `.ts` (not `.py`).  
- The default (`@example/core`) applies if none of the conditions are met, but in this case, condition e is explicitly satisfied.  

**Unresolved alternatives:**  
- If `models` were not present, the team would default to `@example/quality` (condition b).  
- The mapping of `models` to `@example/core` is not explicitly defined in the rules, but inferred from the feedback.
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