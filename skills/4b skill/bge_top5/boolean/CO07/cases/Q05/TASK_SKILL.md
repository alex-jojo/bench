<trajectory_skill id="H02">


The correct team for the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is `@example/quality`, as determined by condition **b** (the path starts with `sdk/tests/`). 

### Skill Induction:
**Observation:** When a file path begins with `sdk/tests/`, the team is `@example/quality`.  
**Evidence:** The path `sdk/tests/orders/...` satisfies condition **b**, leading to the label `@example/quality`, confirmed by feedback.  

**Unresolved Alternatives:**  
- If the path contains directories like `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), those would override **b**. However, in this case, **b** is the first applicable condition.  
- The default (`@example/core`) applies only if none of the conditions are met.  

**Instance-Specific Guidance:**  
- Prioritize **b** over **c**, **d**, or **e** in the path evaluation.  
- The filename ending in `.py` (condition **f**) is irrelevant here, as **b** already determines the team.  

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. Otherwise, check for `generated`, `v2`, or `models` in the directory structure. If none apply, default to `@example/core`.
</trajectory_skill>

<trajectory_skill id="H05">


The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` satisfies condition **c** (a directory component is exactly `generated`). According to the feedback, the correct team is `@example/payments`, which implies that the presence of `generated` in the path maps to the `payments` team. This suggests that the conditions are evaluated in order, and **c** overrides other conditions. 

**Skill:**  
If a directory component is `generated`, the team is `@example/payments`. Otherwise, follow the default rules.  
**Unresolved Alternative:**  
The mapping of `generated` to `payments` is not explicitly defined in the rules, but the example confirms it. Other possibilities (e.g., `generated` mapping to `sdk-tooling`) are ruled out by the feedback.
</trajectory_skill>

<trajectory_skill id="H07">


The correct team for the file path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` is `@example/quality`. 

**Skill Induction:**  
When the path does not satisfy conditions **a** (directory after `sdk/src/` is `payments`), **b** (path starts with `sdk/tests/`), or **c** (directory contains `generated`), and the filename ends with `.py` (condition **f**), the team is `@example/quality`. This is observed in the example where the path meets **f** but not the other conditions. However, this is an untested possibility and may not apply universally. Further examples are needed to confirm this pattern. 

**Instance-Specific Guidance:**  
- **Conditions a, b, c** are evaluated first. If none apply, check **f** (filename ends with `.py`).  
- The default team for this case is `@example/quality`, but this is not guaranteed without additional evidence.  
- **Unresolved Alternatives:** Other scenarios (e.g., paths with `v2` or `models` directories) may map to different teams, but the example only confirms this specific case.
</trajectory_skill>

<trajectory_skill id="H13">


The team for the file `sdk/src/orders/v2/generated/models/dispatch.ts` is determined by the presence of the `generated` directory component (condition c). Since the path includes `generated`, the first true condition is c, which maps to the `@example/payments` team. 

**Skill:**  
If a file path contains a directory component named `generated`, the team is `@example/payments`.  
**Unresolved Alternative:**  
The presence of `v2` or `models` directories (conditions d or e) could also influence the team, but the example confirms `generated` directly maps to `@example/payments`.  
**Instance-Specific Guidance:**  
Prioritize condition c (`generated`) over other conditions when determining the team.
</trajectory_skill>

<trajectory_skill id="H18">


The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` triggers **condition c** (a directory component is exactly `generated`) and satisfies it at depth 4 (`generated` in `orders/v1/generated`). The conditions are evaluated in order: **a** (false), **b** (false), **c** (true), so the team is determined by **c**. However, the submitted label `@example/sdk-tooling` was incorrect, indicating that **c** does not map to `@example/sdk-tooling`. 

**Skill Induction**:  
The presence of `generated` in any directory component (condition c) maps to `@example/core`, not `@example/sdk-tooling`. This contradicts the initial assumption, suggesting that **c** corresponds to `@example/core`. The default (no conditions met) would map to `@example/sdk-tooling`, but this case is resolved by **c**.  

**Conclusion**:  
The correct team is `@example/core`.  

```markdown  
**Skill**: If a directory component is `generated`, the team is `@example/core`.  
**Unresolved Alternative**: If `generated` appears in a different context (e.g., `sdk/tests/generated`), the mapping might vary.  
```
</trajectory_skill>