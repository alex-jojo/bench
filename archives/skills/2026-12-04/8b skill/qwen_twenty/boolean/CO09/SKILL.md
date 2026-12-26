<trajectory_skill id="H01">


**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the owning team is **@example/payments**. This is confirmed by observation H01, where the path `sdk/tests/payments/v2/...` met condition **a** and was correctly labeled as `@example/payments`.  

**Unresolved Alternative:**  
If a path meets both condition **a** and **b** (e.g., `sdk/tests/payments/...`), condition **a** takes precedence due to evaluation order. However, no evidence rules out the possibility that condition **b** could map to a different team in other cases.  

**Guidance:**  
Prioritize condition **a** for paths containing `payments` immediately after `sdk/src/` or `sdk/tests/`. Verify that deeper directories like `v2` or `custom` do not override this rule unless explicitly tested.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that when a path satisfies both conditions a (directory after `sdk/tests/` is `payments`) and b (path starts with `sdk/tests/`), and none of the directories `generated`, `v2`, or `models` are present, the default label `@example/core` is applied. This rules out the possibility that either condition a or b alone would override the default in such cases. The example confirms that overlapping conditions a and b, without triggering c/d/e, result in the default. 

**Skill**: If a path matches both condition a (directory after `sdk/tests/` is `payments`) and condition b (path starts with `sdk/tests/`), and none of the directories `generated`, `v2`, or `models` are present, the default label `@example/core` is used. This scenario is distinct from cases where only a or b is true, and it highlights that overlapping a and b without c/d/e triggers the default. 

**Guidance**: Prioritize checking for overlapping conditions a and b first. If both are true and no c/d/e directories are present, default to `@example/core`. Unresolved: Whether paths with a and b but with c/d/e would map to `@example/sdk-tooling` remains untested.
</trajectory_skill>

<trajectory_skill id="H03">


The observations establish that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. The submitted label `@example/payments` was incorrect for this path, confirming that condition b takes precedence over other conditions. 

**Skill**: Paths beginning with `sdk/tests/` are owned by `@example/quality`. While condition a (payments directory) could override this, the example shows that condition b is evaluated first and applies here. Unresolved: If a path meets both condition a and b, condition b would still take precedence due to order, but this case only involves condition b. 

**Guidance**: Prioritize condition b for `sdk/tests/` paths. Check for `payments` directories only if the path does not start with `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H04">


The observations establish that when a path starts with `sdk/tests/payments/` (satisfying condition a), the team is consistently labeled as `@example/payments`. This is confirmed by the correct feedback for the example path. However, other conditions (e.g., `sdk/tests/` without `payments/` or presence of `generated`, `v2`, or `models` directories) remain untested in this trajectory. The example rules out alternative labels for this specific case but does not provide evidence for how other conditions map to teams. 

**Skill**: If a path starts with `sdk/tests/payments/` (condition a), the team is `@example/payments`. Other conditions (b, c/d/e) may apply in different scenarios but are not validated here. 

**Guidance**: Prioritize condition a for paths under `sdk/tests/payments/`. For other paths, evaluate conditions in order, but further examples are needed to confirm mappings for conditions b, c, d, or e.
</trajectory_skill>

<trajectory_skill id="H05">


The observation establishes that when a path contains the directory component `v2`, the team is `@example/sdk-tooling`. This is supported by the example where the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` triggered the `v2` condition, leading to the correct label being `@example/sdk-tooling` (not `@example/payments`). 

**Skill:**  
If a file path includes the directory component `v2`, the owning team is `@example/sdk-tooling`. This is inferred from the example where `v2` was present, and the correct label was determined by this rule. However, this does not rule out other possibilities (e.g., `v2` might interact with other conditions in different contexts). 

**Unresolved Alternative:**  
The presence of `v2` might sometimes align with other conditions (e.g., `models` or `generated`), but the example only confirms its direct mapping to `@example/sdk-tooling`. Further observations are needed to validate if `v2` consistently maps to this team across all cases.
</trajectory_skill>

<trajectory_skill id="H06">


The example establishes that paths containing a directory named `generated` (condition c) map to `@example/sdk-tooling`. This aligns with the observed correct label. However, the evidence does not rule out other possibilities for paths meeting condition 3 (e.g., `v2` or `models` directories). The skill is specific to the observed case but leaves open alternative explanations for other scenarios. 

**Skill:**  
Paths with a directory named `generated` (regardless of depth) are assigned to `@example/sdk-tooling`. This is supported by observation H06, where `generated` in the path triggered the correct label. Other cases involving `v2` or `models` directories may follow the same rule, but this remains untested.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
When a file path starts with `sdk/tests/` (condition **b**), the owning team is **@example/quality**. This is supported by observation H07, where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/quality`.  

**Unresolved Alternative:**  
Other paths starting with `sdk/tests/` might belong to different teams if additional conditions (e.g., presence of `generated`, `v2`, or `models` directories) are prioritized in other cases. However, this observation only confirms the rule for condition **b**.  

**Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) over other conditions like **c**, **d**, or **e** when determining ownership. Verify with more examples to confirm if other patterns (e.g., `generated` directories) influence team assignment in different contexts.
</trajectory_skill>

<trajectory_skill id="H08">


The observation indicates that the path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the `@example/payments` team. However, the submitted label was `@example/quality`, which was incorrect. This suggests that the team owning the file is `@example/payments`.

**Skill Induction**:  
The path `sdk/tests/payments/...` triggers condition **a**, directly mapping to `@example/payments`. This overrides any potential overlap with condition **b** (starting with `sdk/tests/`) because condition **a** is evaluated first. The example rules out the possibility that `@example/quality` is the correct label for this path. Future cases where the path begins with `sdk/tests/payments/` should default to `@example/payments`, unless another condition (e.g., `c`, `d`, or `e`) explicitly takes precedence.  

**Unresolved Alternative**: If a path satisfies both **a** and **b**, condition **a** remains valid due to its higher priority. However, if a path includes `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**) at any depth, those could override **a** if the conditions are structured differently. This requires further validation.  

**Guidance**: Prioritize condition **a** for paths in `sdk/tests/payments/...` unless explicitly overridden by other conditions.
</trajectory_skill>

<trajectory_skill id="H09">


The observation indicates that the file `dispatch_codec.py` does not meet any of the conditions a (payments directory), b (tests), or the presence of `generated`, `v2`, or `models` directories. The filename ends with `.py`, triggering the default rule. The submitted label `@example/sdk-tooling` was incorrect, implying the correct label is `@example/core`. This aligns with the pattern that files not matching specific directories or tests default to `@example/core`.

**Skill**: When a file path does not satisfy conditions a (payments), b (tests), or contain `generated`, `v2`, or `models` directories, and the filename ends with `.py`, it is owned by `@example/core`. This is supported by the example where the default rule applied, ruling out `@example/sdk-tooling`. However, alternative mappings for the default (e.g., other teams) remain untested.
</trajectory_skill>

<trajectory_skill id="H10">


The observation indicates that the file path `sdk/src/orders/v1/generated/models/dispatch.py` was incorrectly labeled as `@example/core`. Applying the rules:

1. **Condition b** (path starts with `sdk/tests/`) is false.  
2. **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is false (the directory is `orders`).  
3. **Condition c/e** (presence of `generated` or `models` in any directory) is true (both `generated` and `models` appear in the path).  

The third condition maps to `@example/sdk-tooling`, which is the correct label. The submitted label `@example/core` was incorrect, confirming that paths containing `generated` or `models` directories are owned by `@example/sdk-tooling`.  

**Skill**:  
Paths containing `generated` or `models` directories (c/e) are assigned to `@example/sdk-tooling`. However, this does not rule out alternative explanations, such as edge cases where `models` might belong to core. Trajectory ID H10 confirms this rule.  

**Guidance**:  
Prioritize `@example/sdk-tooling` for paths with `generated`, `v2`, or `models` directories. Verify exceptions where `models` might align with core logic.
</trajectory_skill>

<trajectory_skill id="H11">


The observation establishes that paths starting with `sdk/tests/` (fact **b**) are assigned to the **@example/quality** team. The submitted label **@example/payments** was incorrect, confirming that **@example/quality** is the correct owner for such paths. This rules out the possibility that `sdk/tests/` paths belong to **@example/payments**. However, alternative explanations (e.g., nested `payments` directories) remain untested. 

**Skill**: If a path starts with `sdk/tests/`, the team is **@example/quality**. This is supported by trajectory ID H11, where the path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` was correctly mapped to **@example/quality**. Unresolved: Paths with nested `payments` directories (e.g., `sdk/tests/payments/`) may require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


The correct team for the path `sdk/tests/orders/v2/custom/models/test_dispatch.py` is **@example/quality**. The submitted label `@example/core` was incorrect. 

**Skill Induction**:  
Observation H12 establishes that paths starting with `sdk/tests/` (condition b) map to **@example/quality**, not the default `@example/core`. This rules out the possibility that `@example/core` is the default for all unclassified paths. However, the exact mapping of other conditions (e.g., `generated`, `v2`, or `models` directories) remains untested. Future cases involving `sdk/tests/` should prioritize **@example/quality** as the team, while paths with `generated`, `v2`, or `models` directories require further analysis.
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that paths matching **condition a** (i.e., `sdk/src/payments/` or `sdk/tests/payments/`) are consistently assigned to the `@example/payments` team. In the example, the path `sdk/src/payments/v1/generated/models/refund.py` satisfies **condition a** due to the `payments` directory immediately following `sdk/src/`. This overrides other potential conditions like **c** (generated) or **e** (models) because conditions are evaluated in order. 

**Instance-specific guidance**:  
- **Condition a** takes precedence over other conditions.  
- Paths under `sdk/src/payments/` (regardless of nested directories like `v1`, `generated`, or `models`) are always mapped to `@example/payments`.  

**Unresolved alternative**:  
If a path were to satisfy both **condition a** and **condition b** (e.g., `sdk/tests/payments/...`), the order of evaluation would determine the outcome. However, the current trajectory does not include such a case.  

**Provisional skill**:  
When a path starts with `sdk/src/payments/`, assign it to `@example/payments` regardless of nested directories. This is confirmed by trajectory H13.
</trajectory_skill>

<trajectory_skill id="H14">


The observation establishes that paths starting with `sdk/tests/` are assigned to `@example/quality`. This aligns with the example where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was correctly labeled as `@example/quality`. 

**Skill:**  
If a file path begins with `sdk/tests/`, the owning team is `@example/quality`. This is supported by the example trajectory (ID H14), where the condition was met and the label was confirmed correct. 

**Unresolved Alternative:**  
Paths containing `generated`, `models`, or `v2` directories might suggest other teams (e.g., `@example/sdk-tooling`), but these are overridden by condition `b` when applicable. Further observations are needed to confirm if `generated`/`models` directories alone trigger different teams.
</trajectory_skill>

<trajectory_skill id="H15">


The observation indicates that the path `sdk/src/orders/v1/custom/models/dispatch.py` contains a directory named `models` (fact e). According to the rules, this satisfies condition e. If the three conditions are mapped as follows:  
- **Condition a** (payments directory) → `@example/payments`  
- **Condition b** (sdk/tests) → `@example/quality`  
- **Condition e** (models directory) → `@example/sdk-tooling`  
- **Default** (filename ends with `.py`) → `@example/core`  

The correct team for this path is `@example/sdk-tooling`, as the `models` directory triggers condition e. The submitted label `@example/payments` was incorrect.  

**Skill**:  
When a path contains a directory named `models` (fact e), the team is `@example/sdk-tooling`. This is supported by the example where the presence of `models` in the directory hierarchy directly maps to the `sdk-tooling` team. However, the evidence does not rule out alternative mappings (e.g., if `models` were part of another condition), so this remains a provisional rule.  

**Unresolved Alternative**:  
The `models` directory could theoretically be part of a different condition (e.g., `v2` or `generated`), but the example path does not include those components. Further observations are needed to confirm the exact mapping of conditions to teams.
</trajectory_skill>

<trajectory_skill id="H16">


The observations establish that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) are consistently assigned to `@example/payments`. This is confirmed by the correct feedback for H16, where the path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggers condition **a**. 

**Skill**:  
If a path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. This rule is prioritized over other conditions (e.g., `generated`, `v2`, or `models` directories) due to the evaluation order.  

**Unresolved Alternative**:  
Paths containing `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) might still map to other teams (e.g., `@example/sdk-tooling`), but this requires further validation. The current evidence only confirms condition **a**'s validity.  

**Guidance**:  
Prioritize condition **a** for paths in `sdk/src/payments/` or `sdk/tests/payments/`. For other paths, evaluate **b** (tests), then **c/d/e** (generated/v2/models), and finally **f** (filename suffix).
</trajectory_skill>

<trajectory_skill id="H17">


The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/sdk-tooling`. This aligns with the correct label in H17. However, this does not rule out alternative mappings for other conditions (e.g., `generated` directories or `v2` versions) in different contexts. The evidence supports condition b → `@example/sdk-tooling`, but other rules remain untested. 

**Skill:**  
When a path begins with `sdk/tests/`, the team is `@example/sdk-tooling`. This is confirmed by H17, but other conditions (e.g., `generated`, `v2`, or `models`) may override this in different cases. Unresolved: Could `sdk/tests/` paths also fall under `@example/quality` if nested under `models` or `generated`?
</trajectory_skill>

<trajectory_skill id="H18">


The observation for H18 shows that the path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the `@example/payments` team. However, the submitted label was `@example/sdk-tooling`, which is incorrect. The feedback rules out this label, confirming the correct label is `@example/payments`.

**Skill Induction**:  
When the path starts with `sdk/tests/payments/` (condition **a**), the team is **@example/payments**. This is the first condition evaluated, overriding other potential matches like condition **b** (path starts with `sdk/tests/`). While condition **b** is also true, **a** takes precedence due to ordering. This establishes a clear rule for paths in `sdk/tests/payments/`, but alternative explanations (e.g., nested directories like `v2` or `models`) remain untested.  

**Instance-Specific Guidance**:  
- Prioritize condition **a** for paths in `sdk/tests/payments/`.  
- Avoid assuming `@example/sdk-tooling` for such paths unless nested directories (e.g., `v2`, `models`) explicitly indicate tooling ownership.  
- Unresolved: Could `v2` or `models` in the path override condition **a**? Trajectory H18 does not clarify this.
</trajectory_skill>

<trajectory_skill id="H19">


The path `sdk/src/orders/v2/custom/models/dispatch.py` contains the directory `v2` (fact **d**), which triggers the condition **d**. This maps to the label **@example/core** as per the evaluated conditions. 

**Skill Induction**:  
Observations show that when a path includes **v2**, **models**, or **generated** directories (facts **d**, **e**, or **c**), the team is **@example/core**. This is supported by the example where **d** (v2) was present. However, this does not rule out other possibilities (e.g., paths with **generated** might belong to a different team). The evidence confirms **@example/core** for **d** and **e**, but **c** remains untested.  

**Guidance**: Prioritize **d**, **e**, or **c** in the path for **@example/core**. Unresolved: Could **generated** directories map to a different team.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that paths starting with `sdk/src/payments/` (and `sdk/tests/payments/`) are assigned to `@example/payments` via condition **a**, overriding other potential conditions like **c** (e.g., `generated`). The incorrect submission of `@example/quality` for `sdk/src/payments/v2/generated/models/refund.py` confirms that **condition a takes precedence**. However, the presence of `generated` (condition **c**) or `models` (condition **e**) in deeper directories does not override **a**. 

**Skill**: For paths beginning with `sdk/src/payments/` or `sdk/tests/payments/`, the team is always `@example/payments` (condition **a**). Other conditions (e.g., `generated`, `models`, or `v2`) are irrelevant if **a** is satisfied. 

**Unresolved Alternative**: Could `v2` (condition **d**) imply a different team? No, as **a** is checked first. 

**Guidance**: Prioritize condition **a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`. Do not consider deeper directories like `generated` or `models` unless **a** is explicitly false.
</trajectory_skill>