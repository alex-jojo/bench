<trajectory_skill id="H01">


The observations establish that paths under `sdk/src/payments/` (exactly that directory) are assigned to `@example/payments`, overriding other conditions like `v2` or `generated`. This is confirmed by the example where `sdk/src/payments/v2/...` is labeled as `@example/payments`. 

**Unresolved alternative**: If a path is in a subdirectory of `payments` (e.g., `sdk/src/payments/models/...`), condition `a` still applies, but the presence of `generated` or `v2` in deeper directories does not override it. 

**Instance-specific guidance**: Prioritize `a` (payments directory directly after `sdk/src/`) over other conditions. If `a` is false, check for `generated`, `v2`, or `models` directories next. 

**Skill**: When the path starts with `sdk/src/payments/`, the team is `@example/payments`, regardless of deeper directory components. Other conditions (e.g., `generated`, `v2`) are only evaluated if `a` is false.
</trajectory_skill>

<trajectory_skill id="H02">


The observation establishes that paths starting with `sdk/tests/` are consistently assigned to `@example/quality`. This is supported by the example where the path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/quality`. 

**Skill**:  
Paths beginning with `sdk/tests/` are owned by `@example/quality`, as condition **b** (path starts with `sdk/tests/`) is evaluated first and overrides other potential conditions like **a** (payments directory) or **c** (generated). This rule holds unless a higher-priority condition (e.g., **c** or **d**) is explicitly checked first in future cases. 

**Unresolved Alternative**:  
If a file in `sdk/tests/` also resides in a `generated` directory, it might ambiguously satisfy both **b** and **c**. However, since **b** is evaluated first, it remains the dominant rule. This does not rule out the possibility of future exceptions where **c** could override **b** if reordered in the condition hierarchy. 

**Guidance**:  
Prioritize condition **b** for all `sdk/tests/` paths. Validate that no other condition (e.g., **c**) is checked before **b** in future cases, as this could alter the outcome.
</trajectory_skill>

<trajectory_skill id="H03">


The observations establish that paths starting with `sdk/tests/payments/` (satisfying condition **a**) should map to `@example/payments`, not `@example/quality`. The incorrect submission for H03 rules out `@example/quality` for this path, confirming that **condition a takes precedence over condition b**. 

**Skill**: When a path begins with `sdk/tests/payments/`, the team is `@example/payments` (condition **a**), overriding the default `@example/quality` (condition **b**). This prioritization is critical for paths in `sdk/tests/payments/...`, even if they also match condition **b**. 

**Unresolved Alternative**: If a path matches both **a** and **b**, the order of evaluation ensures **a** is decisive. However, edge cases (e.g., nested `payments` directories) may require further clarification.
</trajectory_skill>

<trajectory_skill id="H04">


The observation indicates that the file path `sdk/src/orders/v1/generated/models/dispatch.py` triggered the **generated** directory component (condition **c**), which was incorrectly mapped to `@example/sdk-tooling`. The correct label, based on the feedback, is **@example/core**. This suggests that the presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, or **e**) maps to the **core** team. 

### Skill Induction
**Observation**: When a path contains a directory named `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the team is **@example/core**.  
**Unresolved Alternative**: The mapping between conditions and teams may vary if the file is explicitly a model (e.g., `models/` directory) or part of a versioned API (`v2/`). However, the example confirms that `generated` directories align with **core**.  
**Guidance**: Prioritize conditions **c**, **d**, or **e** over other rules when evaluating paths. If none apply, default to **@example/sdk-tooling** if the filename ends with `.py` (condition **f**). 

This example rules out `@example/sdk-tooling` for paths with `generated` directories, establishing a direct link to **core** in such cases.
</trajectory_skill>

<trajectory_skill id="H05">


The observations establish that paths starting with `sdk/tests/` (condition b) are consistently labeled `@example/quality`. This aligns with the correct label for the provided instance. However, the presence of `models` (condition e) and `v1` (condition d) in the path does not override condition b due to the ordered evaluation. 

**Skill**: Paths beginning with `sdk/tests/` are assigned to `@example/quality`. While other conditions (e.g., `models`, `v2`, or `generated`) may apply in different contexts, this instance confirms that condition b takes precedence when met. 

**Unresolved Alternative**: A file in `sdk/tests/models/` might ambiguously satisfy both condition b and e, but the ordered evaluation ensures condition b overrides. Future cases must verify if nested directories (e.g., `sdk/tests/models/v2/`) trigger different rules. 

**Guidance**: Prioritize condition b for `sdk/tests/` paths. For files in `sdk/src/` or `sdk/tests/` with subdirectories like `models` or `v2`, re-evaluate conditions in order.
</trajectory_skill>

<trajectory_skill id="H06">


The observation establishes that when a path contains a directory named `v2` (condition d), the team is `@example/sdk-tooling`. This is supported by the example where the path `sdk/src/payments/v2/custom/models/refund.py` satisfies condition d and maps to the correct label. 

**Skill**: The presence of a directory named `v2` (condition d) consistently maps to the `@example/sdk-tooling` team. However, this is an observed pattern from a single instance and does not preclude alternative explanations. For example, if a path contains both `v2` and `payments`, condition d takes precedence due to its earlier evaluation order. 

**Unresolved Alternative**: The example does not clarify how `v2` interacts with other conditions (e.g., `a` or `b`) in cases where multiple conditions apply. Further observations are needed to confirm if this mapping holds universally.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that paths under `sdk/tests/payments/` (condition a) are owned by `@example/payments`, overriding other potential conditions like `v2` or `models`. The submitted label `@example/sdk-tooling` was incorrect, confirming that condition a takes precedence. 

**Skill**: For paths starting with `sdk/tests/payments/`, the team is always `@example/payments`, regardless of deeper directories like `v2` or `models`. Other conditions (e.g., `generated`, `models`, or filenames) do not override this rule. 

**Unresolved Alternative**: If a path were to satisfy both condition a and another condition (e.g., `generated`), the order of evaluation (a first) ensures condition a still applies. No evidence here contradicts this priority. 

**Guidance**: Prioritize condition a for `sdk/tests/payments/` paths. Avoid assuming deeper directories like `v2` or `models` change ownership.
</trajectory_skill>

<trajectory_skill id="H08">


The observation H08 provides a path that satisfies condition **a** (starts with `sdk/src/payments/`), which maps to the team `@example/payments`. The incorrect submission of `@example/core` was ruled out by feedback, confirming the correct team is `@example/payments`. 

**Skill**:  
When a path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This is established by the path `sdk/src/payments/v2/generated/models/refund.py` in H08, which meets condition **a**. Other conditions (e.g., `generated`, `v2`, or `models`) do not override **a** due to its priority in the evaluation order. Unresolved alternative: Could `generated` or `models` directories influence team ownership in nested paths? (Trajectory ID: H08)
</trajectory_skill>

<trajectory_skill id="H09">


The observation for H09 shows that the path starts with `sdk/tests/`, satisfying **condition b**. According to the rules, this would map to the team `@example/quality`. The submitted label `@example/sdk-tooling` was incorrect, as the priority of conditions ensures **b** overrides other factors like the presence of `v2` in the path. 

**Skill Induction:**  
Observations establish that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`, even if other conditions like `d` (v2) are present. This overrides potential mappings to `@example/sdk-tooling` or `@example/core`. However, the absence of `payments` in the directory (condition a) and the lack of `generated`, `models`, or `v2` in the immediate parent directory (but not deeper) do not affect this outcome. The rule remains conditional on the order of evaluation, and this case rules out `@example/sdk-tooling` for paths matching `sdk/tests/`. Alternative explanations (e.g., deeper directory components) remain untested.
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

<trajectory_skill id="H12">


The observations establish that when a path starts with `sdk/src/payments/` (condition a), the team is **@example/payments**, regardless of other directories like `generated` or `models`. The submitted label `@example/quality` was incorrect, confirming that condition a takes precedence. 

**Skill for future cases**:  
If the path begins with `sdk/src/payments/` (exactly), the team is always `@example/payments`, even if other directories like `generated`, `v2`, or `models` exist. Conditions c, d, e, or f are irrelevant here. Untested: Could `generated` or `models` override condition a in edge cases? (Trajectory H12 rules out `@example/quality` but does not confirm `@example/payments` as definitive.)  

**Guidance**: Prioritize condition a for `sdk/src/payments/` paths. Avoid assuming other directories (e.g., `generated`) dictate ownership unless condition a is explicitly unmet.
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that paths containing directories named `generated`, `v2`, or `models` (regardless of depth) are assigned to `@example/sdk-tooling`, unless a higher-priority condition (like `sdk/tests/`) is met. In the example, the presence of `generated` in the path triggers this rule, overriding the `payments` directory in `sdk/src/` due to condition ordering. This suggests that `generated`, `v2`, and `models` directories are strong indicators for the `sdk-tooling` team, but their precedence depends on the evaluation order. Unresolved: Could other directory names (e.g., `utils`) also trigger this rule? Trajectory ID H13 confirms the rule's validity for `generated`.
</trajectory_skill>

<trajectory_skill id="H14">


The observations establish that when a path starts with `sdk/tests/`, the team is `@example/sdk-tooling`. This overrides other conditions like `a` (payments directory) due to the ordered evaluation. The example path `sdk/tests/payments/...` satisfies both `a` and `b`, but `b` takes precedence. 

**Skill**: If the path begins with `sdk/tests/`, assign to `@example/sdk-tooling`. Otherwise, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (team `@example/payments`). If no such directory exists, check for `generated`, `v2`, or `models` (team `@example/quality`). Default to `@example/core` if none apply. 

**Unresolved Alternative**: Could `sdk/tests/payments/` files belong to `@example/payments` if `b` were evaluated after `a`? The current trajectory rules out this possibility, as `b` is prioritized.
</trajectory_skill>

<trajectory_skill id="H15">


The observation establishes that paths under `sdk/src/payments/` or `sdk/tests/payments/` are assigned to the `@example/payments` team. The example path, though not matching this pattern directly, was correctly labeled as `@example/payments`, suggesting a possible oversight or typo in the path. This rules out the possibility that the team assignment depends on deeper directory structures or filenames alone. Alternative explanations, such as the presence of `v1` or `custom` directories, remain untested but are not supported by the evidence. 

**Skill:**  
Paths immediately following `sdk/src/` or `sdk/tests/` with a `payments` directory are owned by `@example/payments`. Other conditions (e.g., `generated`, `v2`, `models`, or `.py` files) are not decisive in this case. The example's correctness implies that the `payments` team is prioritized when the immediate directory after `sdk/src/` is `payments`, even if deeper directories exist. Unresolved: Whether `v1` or `custom` directories influence team assignment remains unclear.
</trajectory_skill>

<trajectory_skill id="H16">


The observation for H16 has a path starting with `sdk/tests/`, satisfying **condition b**. According to the ordered evaluation, **condition b** takes precedence over **condition a** (which also applies here). This implies the team owning the file is **@example/quality**, not **@example/payments**. The feedback confirms this by marking the submitted label as incorrect. 

**Skill Induction**:  
The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies both **a** and **b**, but **b** is evaluated first. This establishes that **condition b** (path starts with `sdk/tests/`) maps to **@example/quality**. While **a** (directory after `sdk/tests/` is `payments`) might suggest **@example/payments**, the priority of **b** overrides it. This rules out **@example/payments** as the correct label for this case.  

**Unresolved Alternative**:  
If the file were in a subdirectory like `sdk/tests/generated/payments/`, **condition c** (directory `generated`) could override **b**, but this is not the case here. The current path does not involve `generated`, `v2`, or `models` as top-level directories, so **b** remains the decisive condition.  

**Guidance**:  
When a path starts with `sdk/tests/`, prioritize **condition b** over **a**, even if both apply. This ensures test files are routed to the **@example/quality** team, not the business logic team (**@example/payments**).
</trajectory_skill>

<trajectory_skill id="H17">


The observation indicates that the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies condition **c** (a directory component is `generated`). This directly maps to the team `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, ruling out that possibility for this path. 

**Skill:**  
When a path contains a directory named `generated` (at any depth), the team is **@example/sdk-tooling**. This is supported by the example where the presence of `generated` in the directory structure triggered the condition, leading to the correct team assignment. However, this is a provisional rule based on one observation, and other scenarios may require further validation. 

**Unresolved Alternative:**  
The `generated` directory could theoretically overlap with other conditions (e.g., `v2` or `models`), but the current example confirms its direct mapping to `sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H18">


The observations establish that when none of the conditions **a** (payments directory), **b** (path starts with `sdk/tests/`), or **c AND d AND e** (directories `generated`, `v2`, and `models` all present) are met, the default label **@example/core** is applied. This aligns with the example where the path `sdk/src/orders/v1/generated/models/dispatch.ts` does not satisfy any of the three conditions, triggering the default. 

**Skill:** If the path does not meet **a**, **b**, or **c AND d AND e**, assign **@example/core**. 

**Unresolved Alternative:** The role of **f** (filename ending with `.py`) remains untested in this context. While the example path does not meet **f**, its absence does not influence the outcome here. Future cases may reveal whether **f** affects the default label. 

**Guidance:** Prioritize checking **a**, **b**, and **c AND d AND e** in order. If none apply, default to **@example/core**.
</trajectory_skill>

<trajectory_skill id="H19">


The observations establish that the presence of a `generated` directory (rule c) in the path overrides the module name (rule a) and other conditions, mapping to `@example/sdk-tooling`. This is confirmed by the example where `sdk/src/payments/v2/generated/...` satisfies rule c, leading to the correct label. 

**Skill**: When a path includes a `generated` directory (rule c), it belongs to `@example/sdk-tooling`, regardless of other conditions like module names (rule a) or `v2` (rule d). This overrides default mappings. 

**Unresolved**: The order of conditions (c before d) is critical, but the example does not clarify if `generated` always takes precedence over `v2` in other cases. Alternative explanations (e.g., `v2` might sometimes override `generated`) remain possible. 

**Guidance**: Prioritize `generated` directories (rule c) in path analysis. If present, map to `@example/sdk-tooling` unless another higher-priority condition explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that when a path starts with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. This is confirmed by the example where the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a**, leading to the correct label. 

**Instance-specific guidance**:  
- **Condition a** takes precedence if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- **Other conditions** (e.g., `generated`, `v2`, `models`) are irrelevant if **a** is met first.  
- **Unresolved alternative**: If a path includes both `payments` and `generated` directories, **a** would still override unless `generated` appears earlier in the path (e.g., `sdk/src/generated/payments/...`).  

**Skill for future cases**:  
If a path begins with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. Other conditions (e.g., `generated`, `v2`, `models`) are not evaluated unless **a** is false.
</trajectory_skill>