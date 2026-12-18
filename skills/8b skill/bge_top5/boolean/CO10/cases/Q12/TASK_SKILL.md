<trajectory_skill id="H02">


The observation establishes that paths starting with `sdk/tests/` are consistently assigned to `@example/quality`. This is supported by the example where the path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/quality`. 

**Skill**:  
Paths beginning with `sdk/tests/` are owned by `@example/quality`, as condition **b** (path starts with `sdk/tests/`) is evaluated first and overrides other potential conditions like **a** (payments directory) or **c** (generated). This rule holds unless a higher-priority condition (e.g., **c** or **d**) is explicitly checked first in future cases. 

**Unresolved Alternative**:  
If a file in `sdk/tests/` also resides in a `generated` directory, it might ambiguously satisfy both **b** and **c**. However, since **b** is evaluated first, it remains the dominant rule. This does not rule out the possibility of future exceptions where **c** could override **b** if reordered in the condition hierarchy. 

**Guidance**:  
Prioritize condition **b** for all `sdk/tests/` paths. Validate that no other condition (e.g., **c**) is checked before **b** in future cases, as this could alter the outcome.
</trajectory_skill>

<trajectory_skill id="H04">


The observation indicates that the file path `sdk/src/orders/v1/generated/models/dispatch.py` triggered the **generated** directory component (condition **c**), which was incorrectly mapped to `@example/sdk-tooling`. The correct label, based on the feedback, is **@example/core**. This suggests that the presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, or **e**) maps to the **core** team. 

### Skill Induction
**Observation**: When a path contains a directory named `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the team is **@example/core**.  
**Unresolved Alternative**: The mapping between conditions and teams may vary if the file is explicitly a model (e.g., `models/` directory) or part of a versioned API (`v2/`). However, the example confirms that `generated` directories align with **core**.  
**Guidance**: Prioritize conditions **c**, **d**, or **e** over other rules when evaluating paths. If none apply, default to **@example/sdk-tooling** if the filename ends with `.py` (condition **f**). 

This example rules out `@example/sdk-tooling` for paths with `generated` directories, establishing a direct link to **core** in such cases.
</trajectory_skill>

<trajectory_skill id="H10">


The path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, satisfying condition **b**. According to the rules, this is the first true condition, mapping to the team `@example/quality`. The submitted label `@example/core` was incorrect, confirming that **condition b** takes precedence and assigns the team `@example/quality`.

### Skill Induction
**Observation**: When a path begins with `sdk/tests/`, the team is `@example/quality`.  
**Unresolved Alternative**: If other conditions (e.g., `generated`, `v2`, or `models` directories) are present, they might override this rule, but the example confirms `@example/quality` is correct for `sdk/tests/`-prefixed paths.  
**Guidance**: Prioritize `sdk/tests/` paths as `@example/quality` unless deeper conditions (e.g., `generated`, `v2`, or `models`) explicitly override.  
**Trajectory ID**: H10.
</trajectory_skill>

<trajectory_skill id="H11">


The observation shows that the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` includes the directory `generated`, satisfying condition **c**. According to the rules, this maps to the team **@example/quality**. The submitted label **@example/payments** was incorrect, confirming that **@example/quality** is the correct owner here.

### Skill Induction
**Skill:** Paths containing the directory `generated` (at any depth) are owned by **@example/quality**.  
**Evidence:** Trajectory H11 explicitly rules out **@example/payments** for paths with `generated`, confirming the mapping.  
**Unresolved Alternative:** If a path includes both `generated` and `models`, which condition takes precedence? The rules prioritize condition **c** over **e**, but this requires further testing.  
**Guidance:** Always check for `generated` first, as it directly maps to quality. Other conditions (e.g., `models`, `v2`) are secondary unless `generated` is absent.
</trajectory_skill>

<trajectory_skill id="H17">


The observation indicates that the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies condition **c** (a directory component is `generated`). This directly maps to the team `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, ruling out that possibility for this path. 

**Skill:**  
When a path contains a directory named `generated` (at any depth), the team is **@example/sdk-tooling**. This is supported by the example where the presence of `generated` in the directory structure triggered the condition, leading to the correct team assignment. However, this is a provisional rule based on one observation, and other scenarios may require further validation. 

**Unresolved Alternative:**  
The `generated` directory could theoretically overlap with other conditions (e.g., `v2` or `models`), but the current example confirms its direct mapping to `sdk-tooling`.
</trajectory_skill>