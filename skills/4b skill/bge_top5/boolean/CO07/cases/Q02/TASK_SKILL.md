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

<trajectory_skill id="H06">


The path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, satisfying **condition b**. This triggers the team associated with `sdk/tests/`, which maps to `@example/quality` as the default. The submitted label `@example/payments` was incorrect, confirming the correct team is `@example/quality`.

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains a `v2` directory or `generated` directory, these do not override condition b. The correct label is determined by the first true condition in the order of a → b → c.  

**Unresolved Alternative:**  
The presence of `v2` or `generated` directories might imply other teams, but the rules prioritize `sdk/tests/` as the primary condition. Further observations are needed to confirm if `v2` or `generated` could override condition b in other cases.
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

<trajectory_skill id="H14">


The path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies condition **b** (starts with `sdk/tests/`), which directly maps to the label `@example/quality`. While the path includes `v2` (condition **d**), this is secondary and does not override condition **b**. The feedback confirms the submission was correct, aligning with the rule that **b** takes precedence when true. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the example where `sdk/tests/...` directly matches **b**. Unresolved alternatives include cases where multiple conditions (e.g., **b** and **d**) apply, but **b** is prioritized. Trajectory ID: H14.
</trajectory_skill>