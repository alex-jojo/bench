<trajectory_skill id="H01">


The observation establishes that when a path starts with `sdk/tests/payments/` (satisfying condition a), the correct team is `@example/payments`. This rules out the possibility that such paths belong to `@example/quality` or other teams. However, it does not preclude other paths under `sdk/tests/payments/` from being assigned to different teams if higher-priority conditions apply. 

**Skill:**  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. This is confirmed by the example where the path `sdk/tests/payments/v1/generated/models/refund.test.ts` was incorrectly labeled as `@example/quality`, proving that `@example/payments` is the correct assignment for paths meeting condition a. 

**Unresolved Alternative:**  
Paths under `sdk/tests/payments/` could theoretically belong to other teams if a higher-priority condition (e.g., `generated`, `v2`, or `models`) is also true, but the example shows that condition a takes precedence. Further observations are needed to confirm this.
</trajectory_skill>

<trajectory_skill id="H02">


The observation establishes that when a path does not meet any of the conditions a (payments), b (tests), or (c/d/e) (generated/v2/models), the default label **@example/core** is applied. This aligns with the example where the path "sdk/src/orders/v1/custom/codecs/dispatch_codec.ts" did not satisfy any of these conditions, and the correct label was **@example/core**. However, this is based on a single instance and does not rule out alternative mappings in other cases. 

**Instance-specific guidance**: Prioritize checking for `payments` directories (a) first, then `tests` (b), followed by `generated`, `v2`, or `models` (c/d/e). If none apply, default to **@example/core**. 

**Unresolved alternative**: The example's incorrect submission of **@example/quality** suggests ambiguity in cases where none of the conditions are explicitly met, but the default remains untested in other scenarios.
</trajectory_skill>

<trajectory_skill id="H03">


The observation H03 confirms that paths starting with `sdk/tests/` (condition **b**) are assigned to `@example/quality`. This aligns with the correct label submitted for the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts`. 

**Skill**:  
If a file path starts with `sdk/tests/`, the owning team is `@example/quality`. This is supported by trajectory ID H03.  

**Unresolved Alternative**:  
While paths containing `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) might suggest other teams (e.g., `@example/sdk-tooling`), the order of evaluation ensures **condition b** overrides these in cases where it applies. Further examples are needed to confirm how **c**, **d**, or **e** interact with other conditions.
</trajectory_skill>

<trajectory_skill id="H04">


The observation shows that when the path contains a directory named `generated`, the correct team is `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, ruling out that possibility. The presence of `generated` in the path (e.g., `sdk/src/orders/v2/generated/models/dispatch.ts`) directly triggers this rule. 

**Skill**: If the path includes a directory named `generated`, the team is `@example/sdk-tooling`. This is supported by the observation where `generated` was present, and the correct label was not `@example/quality`. Other possibilities (e.g., `@example/core` or `@example/payments`) remain untested but are excluded by the condition hierarchy. 

**Instance-specific guidance**: Prioritize checking for `generated` directories in the path before evaluating other conditions. This rule applies regardless of the file type or deeper directory structure.
</trajectory_skill>

<trajectory_skill id="H05">


The observations establish that when a path starts with `sdk/tests/payments/` (satisfying condition a), the team is consistently labeled as `@example/payments`, overriding other potential conditions like `b` (path starts with `sdk/tests/`). This is confirmed by the correct feedback for the example path. 

**Skill**: If the path begins with `sdk/tests/payments/`, the team is always `@example/payments`, regardless of other directory components (e.g., `v2`, `custom`, or `codecs`). This is validated by the example where `sdk/tests/payments/v2/...` maps to `@example/payments`. 

**Unresolved Alternative**: While condition `d` (presence of `v2`) might suggest a different team (e.g., `@example/sdk-tooling`), the order of evaluation ensures condition `a` takes precedence. However, this does not rule out scenarios where `v2` could influence labeling in other contexts. 

**Guidance**: Prioritize condition `a` for paths under `sdk/tests/payments/`. For paths under `sdk/tests/` but not `payments/`, evaluate condition `b` next. If none apply, check for `c`, `d`, or `e` (condition 3), and default to `@example/core` if all fail.
</trajectory_skill>

<trajectory_skill id="H06">


The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/sdk-tooling`. This is confirmed by the correct feedback for the example path. 

**Skill:**  
Paths beginning with `sdk/tests/` are owned by `@example/sdk-tooling`. This rule applies even if other conditions (like `generated` directories) are present, as condition b is evaluated first. 

**Unresolved Alternative:**  
If a path satisfies both condition b and another condition (e.g., `generated`), the priority of condition b ensures it overrides other rules. However, this does not rule out scenarios where other conditions might take precedence in different contexts. 

**Guidance:**  
For paths starting with `sdk/tests/`, directly assign `@example/sdk-tooling` without further checks. Verify that no earlier conditions (e.g., `payments` directory) apply to override this rule.
</trajectory_skill>

<trajectory_skill id="H07">


The observations indicate that paths containing the directory `generated` at any depth are assigned to `@example/sdk-tooling`, overriding other conditions like `a` (payments) if the conditions are ordered with `c` first. 

**Skill:**  
When a path includes the directory `generated` at any depth, it is mapped to `@example/sdk-tooling`, taking precedence over conditions like `a` (payments) if the evaluation order prioritizes `c` (generated) first. This rules out the possibility that `@example/payments` is the correct team for such paths. 

**Unresolved Alternative:**  
The exact order of conditions (e.g., whether `c` is evaluated before `a`) remains implicit, but the feedback confirms that `@example/payments` is incorrect for this case.
</trajectory_skill>

<trajectory_skill id="H08">


The observation establishes that paths starting with `sdk/tests/` (condition **b**) map to `@example/quality`. The incorrect submission of `@example/sdk-tooling` for H08 confirms this rule. However, the presence of `generated` (condition **c**) in the path does not override condition **b** due to the ordered evaluation. This rules out the possibility that `generated` directories alone determine the team when **b** is true. 

**Skill:**  
If a path starts with `sdk/tests/`, the team is `@example/quality`. The presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**) does not override this rule.  

**Unresolved Alternative:**  
Could condition **c** (e.g., `generated`) take precedence over **b** in some cases? The trajectory does not provide evidence for this, as **b** is evaluated first.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that paths starting with `sdk/tests/payments/` (condition a) are consistently assigned to `@example/payments`. This is confirmed by the correct feedback for H09, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` triggered condition a. 

**Skill**: When a path begins with `sdk/tests/payments/`, the team is `@example/payments` (condition a). This overrides other conditions (e.g., `generated`, `v2`, or test files) due to the ordered evaluation. 

**Unresolved Alternative**: If a path meets both condition a and another condition (e.g., `generated`), condition a still takes precedence. However, this scenario has not been observed in the trajectory. 

**Guidance**: Prioritize condition a for paths under `sdk/tests/payments/`. Do not assume `generated` or `v2` directories override it.
</trajectory_skill>

<trajectory_skill id="H10">


The observation establishes that when the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), the team is **@example/payments**. This is confirmed by the example path `sdk/tests/payments/v1/custom/models/test_refund.py`, which satisfies **a**. 

Other conditions (e.g., **b** for `sdk/tests/` paths, **c**/**d**/**e** for `generated`, `v2`, or `models` directories, or **f** for `.py` files) are not tested in this case, so their mappings remain unresolved. The default (`@example/core`) is also untested here. 

**Skill:** If the path’s immediate directory after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`, or `.py` files) are untested and may map to other teams. The default (`@example/core`) applies only if none of the conditions are met. 

**Unresolved Alternative:** The example does not confirm whether `sdk/tests/` paths (condition **b**) or `.py` files (condition **f**) map to other teams. Future observations are needed to clarify these mappings.
</trajectory_skill>

<trajectory_skill id="H11">


The observation shows that the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies **condition a** (the directory `payments` immediately follows `sdk/src/`). According to the rules, this directly maps to the `@example/payments` team. The submitted label `@example/core` was incorrect, confirming that **condition a** overrides other possibilities here. 

**Skill Induction:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments** (condition a). This example rules out the possibility of using `@example/core` for such paths. However, alternative explanations (e.g., nested directories or filename patterns) remain untested in this case. Future instances should prioritize condition a unless overridden by higher-priority rules (e.g., `generated`, `v2`, or `models` directories). 

**Instance Guidance:**  
- **Rule Priority:** Condition a takes precedence over other conditions.  
- **Unresolved Alternative:** If a path includes `v1` (as here), does it affect team ownership? The current data does not clarify this.  
- **Action:** Always check for `payments` immediately after `sdk/src/` or `sdk/tests/` first.
</trajectory_skill>

<trajectory_skill id="H12">


The observation indicates that the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` meets condition **c** (a directory component is `generated`), which maps to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, confirming that the correct team is `@example/sdk-tooling` for paths containing `generated` directories. 

**Skill**: If a path includes a directory named `generated`, the team is `@example/sdk-tooling`. This is supported by the example where the path satisfied condition **c** and the submitted label was ruled out. However, alternative mappings (e.g., `generated` belonging to another team) remain untested. 

**Guidance**: Prioritize condition **c** for paths with `generated` directories. Unresolved: Could `generated` directories belong to `@example/core` in edge cases?
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that paths matching **condition a** (i.e., `sdk/tests/payments/` as the immediate directory after `sdk/tests/`) are assigned to `@example/payments`. This is confirmed by the correct feedback for the example path. 

**Skill**: When a path starts with `sdk/tests/payments/` (immediately after `sdk/tests/`), the team is `@example/payments`. Other conditions (e.g., `b`, `c`, `d`, or `e`) are irrelevant if condition a is met. 

**Unresolved Alternative**: If a path satisfies both condition a and condition b (e.g., `sdk/tests/payments/...`), condition a still takes precedence. However, no example exists to confirm whether condition b could override condition a in such a case.
</trajectory_skill>

<trajectory_skill id="H14">


The observation indicates that when a path satisfies condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`), the correct team is **@example/payments**. However, the submitted label **@example/core** was incorrect, suggesting confusion between conditions **a** and **b**. 

### Skill Induction
**Provisional Skill**: If a path meets condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**. This takes precedence over condition **b** (path starts with `sdk/tests/`). 

**Unresolved Alternative**: The example highlights that condition **a** is evaluated first, but users might mistakenly prioritize condition **b** if the path starts with `sdk/tests/`. This ambiguity could lead to incorrect team assignments unless explicitly clarified. 

**Instance Guidance**: Always check condition **a** first. If satisfied, assign `@example/payments` regardless of other conditions. For paths starting with `sdk/tests/` but not meeting **a**, evaluate subsequent conditions (e.g., **b**, **c/d/e**). 

**Feedback Implication**: The incorrect submission reinforces the need to prioritize condition **a** over **b** in such cases.
</trajectory_skill>

<trajectory_skill id="H15">


The observations establish that paths under `sdk/tests/payments/` (condition a) are assigned to the `@example/payments` team. This is confirmed by the correct label in the example. However, the mapping of other conditions (e.g., condition b for `sdk/tests/`) to labels like `@example/quality` remains untested. The example rules out the possibility that this path would default to `@example/sdk-tooling` or `@example/core`. 

**Skill for future cases**:  
If a path’s directory structure includes `payments` immediately after `sdk/src/` or `sdk/tests/`, assign it to `@example/payments`. This applies even in test directories. Unresolved: Paths in `sdk/tests/` without a `payments` subdirectory may fall to `@example/quality`, but this requires further validation.  

**Instance-specific guidance**:  
Prioritize condition a over other conditions. Avoid assuming `@example/sdk-tooling` unless explicitly triggered by conditions c, d, or e.
</trajectory_skill>

<trajectory_skill id="H16">


The observations establish that when a path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, overriding other conditions like test file suffixes (`.test.ts`). The incorrect submission of `@example/quality` for this path is ruled out by condition **a**. 

**Skill**: If a path begins with `sdk/tests/payments/`, the team is **@example/payments**, regardless of test suffixes or other directories. Unresolved: Could condition **b** (test paths) ever override **a**? Trajectory H16 rules out this possibility for this instance. 

**Guidance**: Prioritize condition **a** for `sdk/tests/payments/` paths. Test files in this directory belong to payments, not quality.
</trajectory_skill>

<trajectory_skill id="H17">


The example observation H17 confirms that paths containing `generated`, `v2`, or `models` directories at any depth are assigned to `@example/sdk-tooling`. This aligns with the rule that **any occurrence of `generated`, `v2`, or `models` in the directory structure triggers the `sdk-tooling` team**. However, this rule is only tested in this case, and other conditions (like `payments` or `sdk/tests`) could override it if present. The filename ending with `.py` (fact `f`) is not part of the condition logic here, leaving open the possibility that `.py` files might follow different rules in other contexts. 

**Skill:**  
Paths containing `generated`, `v2`, or `models` directories at any depth are owned by `@example/sdk-tooling`. This is supported by H17, but untested for overlaps with other conditions (e.g., `payments` or `sdk/tests`). The `.py` file extension (fact `f`) does not currently influence the classification.
</trajectory_skill>

<trajectory_skill id="H18">


The observation indicates that the path `sdk/src/orders/v2/custom/models/dispatch.ts` does not satisfy any of the three conditions (a, b, or c). Condition **a** fails because the directory after `sdk/src/` is `orders`, not `payments`. Condition **b** fails because the path does not start with `sdk/tests/`. Condition **c** fails because no directory component is `generated`. Thus, the default label `@example/core` is applied. The submitted label `@example/quality` is incorrect, ruling out that option for this path. 

**Skill**: When none of the conditions (a, b, c) are met, the default label `@example/core` is used. This example confirms that paths without `payments`, `sdk/tests/`, or `generated` directories default to `@example/core`. However, other factors (e.g., filename extensions) are not explicitly tied to the conditions here. Unresolved: The role of `v2` or `models` directories in the default case remains unclear.
</trajectory_skill>

<trajectory_skill id="H19">


The observation establishes that when a path starts with `sdk/tests/`, the team is `@example/sdk-tooling`. This is supported by the correct labeling of the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` as `@example/sdk-tooling` (trajectory H19). While this example confirms a mapping between condition **b** and the team `@example/sdk-tooling`, it does not rule out alternative mappings for other conditions. For instance, other paths under `sdk/tests/` could theoretically fall under different teams if additional rules or exceptions exist. However, this instance specifically validates the association between **b** and `@example/sdk-tooling`. 

**Guidance**: Prioritize condition **b** (paths starting with `sdk/tests/`) as mapping to `@example/sdk-tooling`. Unresolved alternatives include potential overlaps with other conditions (e.g., `generated`, `v2`, or `models` directories) or edge cases where multiple conditions apply. Always verify against the full set of rules when ambiguity arises.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that when a file path starts with `sdk/src/payments/` (condition a), the team is consistently labeled as `@example/payments`. This is confirmed by the example path `sdk/src/payments/v1/custom/models/refund.py`, where condition a is met first, overriding other potential conditions like `models` (e). 

**Skill**: If a file path begins with `sdk/src/payments/`, the team is `@example/payments`. This rule takes precedence over other conditions (e.g., `models` directories) due to the ordered evaluation. 

**Unresolved Alternative**: If a path includes `models` but does not meet condition a (e.g., `sdk/src/models/file.py`), the team might default to another label (e.g., `@example/quality` or `@example/sdk-tooling`), but this requires further data to confirm. The current evidence only supports condition a's priority. 

**Guidance**: Always check condition a first. If satisfied, assign `@example/payments`. For paths under `sdk/src/payments/` with nested directories (e.g., `v1`, `custom`), the team remains the same.
</trajectory_skill>