<trajectory_skill id="H01">


The observation establishes that when a path starts with `sdk/src/payments/` (condition a), the team is **@example/payments**, overriding other potential conditions like `generated` (c) or `v2` (d). The submitted label `@example/core` was incorrect, confirming that condition a takes precedence. 

**Skill:** If a path begins with `sdk/src/payments/`, the team is always `@example/payments`, regardless of other directory components like `generated`, `v2`, or `models`. This rules out alternative labels like `@example/core` or `@example/quality` in this context. 

**Unresolved Alternative:** Could a `generated` directory (c) override condition a if checked first? No, because the conditions are evaluated in order, and condition a is prioritized. 

**Guidance:** Always check condition a first. If satisfied, assign `@example/payments`. Otherwise, proceed to conditions b, c/d/e, or default to f.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that when a path contains any directory named `generated`, `v2`, or `models` at any depth, the team is consistently assigned to `@example/core`. This overrides other conditions like `a` (payments) or `b` (tests). The example path includes `generated` and `v2`, triggering this rule. 

**Skill**: If the path contains a directory named `generated`, `v2`, or `models` at any depth, the team is `@example/core`. This rule takes precedence over other conditions. 

**Unresolved Alternative**: Could the presence of `v2` or `models` indicate a different team (e.g., `@example/sdk-tooling`)? However, the example confirms `core` as the correct label, ruling out this possibility for this instance.
</trajectory_skill>

<trajectory_skill id="H03">


The example path "sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts" satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). According to the rules, this maps to the `@example/payments` team. The submitted label `@example/core` was incorrect, confirming that **condition a** takes precedence and the correct label is `@example/payments`.

### Skill
When a path starts with `sdk/tests/payments/` (i.e., the directory after `sdk/tests/` is `payments`), the owning team is **@example/payments**. This is supported by the example where condition a was true, and the correct label was confirmed to be `@example/payments`. 

### Unresolved Alternative
If a path contains `generated`, `v2`, or `models` directories (conditions c/d/e), the team might default to `@example/sdk-tooling`, but this is not tested here. The example confirms that condition a overrides other possibilities.
</trajectory_skill>

<trajectory_skill id="H04">


The observations indicate that paths containing directories named `generated`, `v2`, or `models` (conditions c, d, e) are assigned to `@example/sdk-tooling`. The example path `sdk/src/orders/v2/generated/models/dispatch.ts` includes all three directories, triggering this rule. The incorrect submission of `@example/core` was ruled out by feedback, confirming the correct label is `@example/sdk-tooling`. 

**Skill**: Paths with `generated`, `v2`, or `models` directories are owned by `@example/sdk-tooling`. This is supported by the example where these directories were present, and the feedback invalidated the `@example/core` label. Unresolved: Could there be exceptions if these directories appear in non-standard contexts (e.g., nested under `payments`)?
</trajectory_skill>

<trajectory_skill id="H05">


The example observation confirms that paths containing the directory component `models` (fact **e**) are assigned to `@example/core`. This aligns with the rule that **e** (a directory component is `models`) maps to the core team. The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` includes `models` in its directory structure, triggering **e** before other conditions like **b** (starting with `sdk/tests/`). This establishes that **e** takes precedence over **b** in this context, ensuring the correct team is selected. 

**Skill**: When a path includes the directory component `models` (fact **e**), it is assigned to `@example/core`, overriding other conditions like **b** (tests) if evaluated later. This is supported by observation H05. Unresolved: If multiple conditions (e.g., **e** and **b**) apply, the order of evaluation remains critical but untested in other cases.
</trajectory_skill>

<trajectory_skill id="H06">


The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to the `@example/quality` team. This aligns with the correct label submitted for the example path. However, this single instance does not rule out alternative mappings for other conditions. For instance, while `sdk/tests/` paths are consistently mapped to quality, other conditions (e.g., `generated`, `v2`, or `models` directories) might still map to different teams in other cases. Further examples are needed to confirm consistency. 

**Skill for future cases**:  
If a path starts with `sdk/tests/`, assign it to `@example/quality`. This is supported by the observation (ID H06). Unresolved: Other conditions (e.g., `generated`, `v2`, or `models`) may map to different teams, but this requires additional data to confirm.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that paths starting with `sdk/tests/payments/` (satisfying condition a) are assigned to `@example/payments`, overriding the `sdk/tests/` prefix (condition b). This rules out the possibility that `@example/quality` owns such paths in this context. However, if a path starts with `sdk/tests/` but lacks the `payments` directory immediately after, condition b would apply. 

**Skill:**  
When a path starts with `sdk/tests/payments/`, it belongs to `@example/payments` (condition a), even if it also matches `sdk/tests/` (condition b). This overrides condition b. Unresolved: If a path starts with `sdk/tests/` but lacks the `payments` directory, condition b would apply, but this case does not occur here.  

**Guidance:**  
Prioritize condition a over condition b. For paths under `sdk/tests/payments/`, use `@example/payments`. For other `sdk/tests/` paths, evaluate further conditions (e.g., presence of `generated`, `v2`, or `models`).
</trajectory_skill>

<trajectory_skill id="H08">


The observations establish that paths starting with `sdk/tests/` are assigned to `@example/quality` (H08). This aligns with the rule that condition **b** (path starts with `sdk/tests/`) takes precedence. 

**Skill**: If the path begins with `sdk/tests/`, the team is `@example/quality`.  
**Unresolved**: Could there be exceptions where `sdk/tests/` files belong to another team? Not ruled out yet.
</trajectory_skill>

<trajectory_skill id="H09">


The observation establishes that paths starting with `sdk/tests/` are consistently assigned to `@example/quality`. This aligns with condition **b**, which prioritizes test-related files under the quality team. The presence of `generated` or `v2` directories in the path (e.g., `generated/codecs`) does not override this rule, as condition **b** is evaluated first. 

**Skill:**  
Paths beginning with `sdk/tests/` are owned by `@example/quality`, regardless of deeper directory structures. This is confirmed by H09, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`.  

**Unresolved Alternative:**  
If a path starts with `sdk/tests/` but contains `generated` or `v2` directories, could it belong to a different team (e.g., `@example/sdk-tooling`)? The current evidence does not address this, as condition **b** takes precedence. Further observations would clarify whether such paths are exceptions.
</trajectory_skill>

<trajectory_skill id="H10">


The observation establishes that when a directory component is exactly `generated`, the file is assigned to `@example/core`. This aligns with the example where `sdk/src/orders/v1/generated/...` satisfies condition `c` and maps to `@example/core`. While the rules mention other facts (`d`, `e`, `f`), this instance only tests `c`, leaving ambiguity about how other facts might interact. The skill is provisional and applies specifically to paths containing `generated` directories. 

**Skill:**  
If a directory component in the path is exactly `generated`, assign to `@example/core`.  

**Unresolved Alternative:**  
The mapping of other facts (`d`, `e`, `f`) to labels remains untested. For example, a path like `sdk/src/payments/v2/models/file.py` could trigger `d` (v2) or `e` (models), but their corresponding labels are not confirmed.  

**Guidance:**  
Prioritize `c` (generated) as the primary rule for `@example/core`. Further observations are needed to validate interactions with `d`, `e`, and `f`.
</trajectory_skill>

<trajectory_skill id="H11">


The path `sdk/src/orders/v2/custom/models/dispatch.ts` includes the directory `v2`, which satisfies condition **d** (a directory component is exactly `v2`). However, the submitted label `@example/sdk-tooling` was marked as incorrect. This implies the correct label must align with another mapping. Given the feedback, the correct label is **@example/core**, as the presence of `v2` (condition d) likely maps to this team. 

**Skill Induction:**  
Observations establish that directories containing `v2` (condition d) are associated with `@example/core`. However, this is based on a single example, and other conditions (e.g., `models` or `.py` files) might also trigger this label. The evidence rules out `@example/sdk-tooling` for this instance but does not confirm it for all cases. Alternative mappings (e.g., `v2` → `@example/quality`) remain possible without further data.
</trajectory_skill>

<trajectory_skill id="H12">


The example observation confirms that paths under `sdk/tests/payments/` (condition a) are assigned to `@example/payments`. This aligns with the rule that the directory immediately after `sdk/tests/` being `payments` determines ownership. The filename's `.py` extension (condition f) is irrelevant here. 

**Skill:**  
If the path starts with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), the team is `@example/payments`. This is supported by observation H12, where the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` was correctly labeled as `@example/payments`.  

**Unresolved Alternative:**  
If a path satisfies both condition a (e.g., `sdk/tests/payments/`) and condition b (e.g., `sdk/tests/`), condition a takes precedence due to ordering. However, this relies on the assumption that condition a is evaluated before condition b, which is not explicitly stated in the rules.
</trajectory_skill>

<trajectory_skill id="H13">


The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` satisfies condition **c** (directory component is `generated`) and **b** (path starts with `sdk/tests/`). However, the first true condition in the ordered evaluation is **b**, which would typically map to `@example/quality`. Since the feedback indicates this was incorrect, the correct label must derive from another condition. The presence of `generated` in the path (condition **c**) suggests the file is generated code, which aligns with the `@example/sdk-tooling` team. This implies the conditions are ordered such that **c** precedes **b**, and the mapping of **c** to `@example/sdk-tooling` is correct. 

**Skill**: Files in directories named `generated` (condition **c**) are owned by `@example/sdk-tooling`, overriding other conditions like `sdk/tests/` (condition **b**) if **c** is evaluated first. This example rules out the assumption that `sdk/tests/` always maps to `@example/quality`. Unresolved: Whether `generated` directories are always associated with `@example/sdk-tooling` or if other factors (e.g., file type) influence the team.
</trajectory_skill>

<trajectory_skill id="H14">


The observations establish that paths starting with `sdk/src/payments/` (condition a) map to the `@example/payments` team. The submitted label `@example/quality` was incorrect, confirming that condition a takes precedence. The presence of `generated` (condition c) or `v1` (condition d) does not override condition a here. 

**Skill:**  
When a path starts with `sdk/src/payments/`, the team is `@example/payments` unless another condition (e.g., `generated`, `v2`, or `models`) explicitly overrides it. The example rules out `@example/quality` for this path, but other paths with `generated` or `v1` might still fall under `@example/sdk-tooling` or `@example/core` if conditions c/d/e are prioritized. 

**Guidance:**  
Prioritize condition a for `sdk/src/payments/` paths. Check for `generated`, `v2`, or `models` only if condition a is false. Unresolved: Could `generated` directories in `sdk/src/payments/v1/generated/` imply `@example/sdk-tooling`?
</trajectory_skill>

<trajectory_skill id="H15">


The observations indicate that when a file path includes the directory `models`, the correct team is `@example/core`. This suggests that the presence of `models` in the path overrides other conditions. However, this does not rule out alternative explanations, such as the possibility that other conditions (e.g., `a`, `b`, or `c/d/e`) might also influence the outcome in different contexts. The example confirms that `@example/core` is the correct label for paths containing `models`, but further validation is needed to establish a definitive rule. 

**Skill:**  
If the path contains a directory named `models`, the team is `@example/core`. This is supported by the example where `models` is present in the path. However, other conditions (e.g., `a`, `b`, or `c/d/e`) may still influence the outcome in different scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


The observations establish that when none of the conditions (a, b, c, d, e) are met, the default label "@example/core" is applied. This is confirmed by the example where the path "sdk/src/orders/v1/custom/codecs/dispatch_codec.ts" does not satisfy any of the conditions, leading to the correct assignment of "@example/core". 

**Skill**: If the file path does not meet conditions a (payments directory), b (tests root), c (generated), d (v2), or e (models), assign to "@example/core". 

**Unresolved Alternative**: The example does not test cases where other conditions might apply, so other label mappings remain untested.
</trajectory_skill>

<trajectory_skill id="H17">


The observations establish that when a path starts with `sdk/tests/` (condition b), the team is **@example/quality**. The submitted label **@example/payments** was incorrect, confirming that files in `sdk/tests/` are not owned by payments. 

**Skill**:  
Files under `sdk/tests/` (condition b) are assigned to **@example/quality**, regardless of other directories like `generated`, `v2`, or `models`. The presence of these directories does not override condition b.  

**Unresolved Alternative**:  
If a file path satisfies both condition b and another condition (e.g., `generated/models/`), the order of evaluation (b > c/e/d) ensures condition b takes precedence. However, no historical data exists to test this edge case.  

**Guidance**:  
Always prioritize condition b for `sdk/tests/` paths. Other directories (generated, v2, models) are secondary and do not alter the team assignment unless explicitly part of a different condition.
</trajectory_skill>

<trajectory_skill id="H18">


The observations establish that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` via condition **a**. The incorrect submission of `@example/sdk-tooling` for `sdk/src/payments/v2/...` highlights a misapplication of rules, as condition **a** is triggered by the immediate `payments` directory after `sdk/src`. 

**Skill**: When a path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the team is always `@example/payments`, regardless of deeper directories like `v2` or `codecs`. Unresolved: Could overlapping directory names (e.g., `payments` in subpaths) confuse condition **a**? The rules explicitly ignore such cases. 

**Guidance**: Prioritize condition **a** for paths with `payments` immediately after `sdk/src` or `sdk/tests`. Avoid assuming deeper directories (e.g., `v2`, `codecs`) override this rule.
</trajectory_skill>

<trajectory_skill id="H19">


The observation shows that the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` starts with `sdk/tests/` (condition **b**), which should map to the **@example/quality** team. However, the submitted label was **@example/payments**, which is incorrect. This rules out the possibility that paths in `sdk/tests/` belong to the payments team. The correct team for paths starting with `sdk/tests/` is **@example/quality**, as condition **b** takes precedence over other conditions.

**Skill:**  
Paths starting with `sdk/tests/` are owned by **@example/quality**, not **@example/payments**. This observation invalidates the assumption that `sdk/tests/` directories belong to the payments team. While other conditions (e.g., `payments` subdirectories) might override this in specific cases, this example confirms that **condition b** directly maps to **@example/quality**.  

**Unresolved Alternative:**  
If a path in `sdk/tests/` also contains a `payments` directory (condition **a**), the team might still be **@example/payments**. However, this example does not involve such a scenario.
</trajectory_skill>

<trajectory_skill id="H20">


The observation indicates that the path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` was labeled as `@example/sdk-tooling`, but this was incorrect. Applying the rules:

1. **Condition b** (path starts with `sdk/tests/`) is true.  
2. **Condition c** (directory contains `generated`) is also true, but **condition b** takes precedence due to ordering.  
3. **Condition b** maps to the `@example/quality` team.  

The submitted label `@example/sdk-tooling` was incorrect because the path meets **condition b** first, which assigns ownership to `@example/quality`.  

**Skill:**  
Paths starting with `sdk/tests/` (condition b) are owned by `@example/quality` unless another condition (e.g., `payments` directory in `sdk/src/payments/`) is explicitly met first. The presence of `generated` directories (condition c) does not override condition b due to ordering.  

**Unresolved Alternative:** If conditions were ordered differently (e.g., `c/d/e` before `b`), the outcome might vary. However, the current trajectory confirms `@example/quality` as the correct label for paths matching condition b.
</trajectory_skill>