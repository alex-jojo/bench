<trajectory_skill id="H02">


The path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not match any of the conditions (a, b, c, d, e) and falls into the default category. The filename ends with `.ts`, which is not `.py` (f is false), and no directory components match `generated`, `v2`, or `models`. The path is under `sdk/src/`, which is part of the SDK's source code. Based on the structure and absence of specific conditions, the default team is determined to be `@example/core`.

**Skill:**  
The default team for paths under `sdk/src/` without matching any of the conditions (a, b, c, d, e) is `@example/core`. However, this is an untested possibility, and further observations are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H03">


The file path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfies **condition b** (path starts with `sdk/tests/`), which takes precedence over other conditions. The correct team is determined by this condition. The submitted label `@example/sdk-tooling` was incorrect, indicating that the team should be `@example/quality`.

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If any of `generated`, `v2`, or `models` directories are present, the team is `@example/sdk-tooling`. If none of these apply, the default is `@example/core`.  

**Unresolved Alternative:**  
The presence of `v2` in the path might suggest `@example/sdk-tooling`, but condition b (starting with `sdk/tests/`) overrides it, confirming `@example/quality` as the correct team.
</trajectory_skill>

<trajectory_skill id="H12">


The correct team for the file path `sdk/src/orders/v1/custom/models/dispatch.ts` is determined by the presence of the `models` directory component (condition e). Since the path includes `models` as a directory, the team is mapped to `@example/core`. 

**Skill Induction:**  
The path includes the directory `models`, which triggers the team `@example/core`. This is confirmed by the example where the correct label was `@example/core` when `models` was present. However, this is an untested possibility, as other conditions (e.g., `generated`, `v2`, or `payments`) could also influence the team if they were present. The evidence rules out `@example/payments`, `@example/sdk-tooling`, and `@example/quality` in this case, but the default (`@example/quality`) remains unresolved without further examples. 

**Instance-Specific Guidance:**  
- If the path contains `models`, the team is `@example/core`.  
- If `generated` or `v2` is present, the team would be `@example/sdk-tooling` or `@example/core`, respectively.  
- The default team (`@example/quality`) applies only if none of the conditions are met.  

**Unresolved Alternative:**  
The presence of `models` could also be influenced by other conditions (e.g., `v2` or `generated`), but the example only confirms `models` as the trigger. Further examples are needed to validate other conditions.
</trajectory_skill>

<trajectory_skill id="H18">


The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by evaluating the three conditions in order. 

1. **Condition a**: The directory immediately after `sdk/src/` is `orders`, not `payments` → **false**.  
2. **Condition b**: The path does not start with `sdk/tests/` → **false**.  
3. **Condition e**: The path does not contain a directory named `models` → **false**.  

Since none of the three conditions are true, the **default** team is used, which is `@example/core`. 

**Skill**:  
The team is determined by checking if the path meets specific directory or file criteria. If none of the conditions (a, b, e) are satisfied, the default team `@example/core` is assigned. The presence of `generated` or `v2` directories does not override this logic in this context.  

**Instance-specific guidance**:  
- Conditions `a` (payments), `b` (tests), and `e` (models) take precedence.  
- If none are met, the default `@example/core` is used.  
- Other facts (e.g., `generated`, `v2`, `.py`) do not influence the team assignment in this case.
</trajectory_skill>

<trajectory_skill id="H20">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` does not meet any of the conditions **c**, **d**, or **e** (no `generated`, `v2`, or `models` directories). Since none of the three conditions are satisfied, the **default** is applied. The filename ends with `.py`, which aligns with **condition f**, but the default mapping is not explicitly defined in the problem. However, the path lies in `sdk/src/`, which is part of the SDK's core infrastructure, and the filename's `.py` extension suggests a utility or core component. The user's incorrect submission of `@example/sdk-tooling` implies the correct team is not related to tooling. Based on the path's structure and the absence of specific conditions, the most plausible team is **@example/core**.

**Skill:**  
If a file path does not match any of the conditions **c**, **d**, or **e**, and the filename ends with `.py`, the team is **@example/core** unless explicitly ruled out by other context.  

**Unresolved Alternative:**  
The default could also map to `@example/payments` if the `orders` directory is part of a payments module, but this is not confirmed by the given conditions.
</trajectory_skill>