<trajectory_skill id="H01">


The observation establishes that when a path meets condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the correct team is **@example/payments**. The submitted label **@example/sdk-tooling** was incorrect, confirming that condition **a** takes precedence over other conditions like **d** (presence of `v2`). This rules out the possibility that `v2` alone determines ownership in this case. 

**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. The presence of `v2` or other directories does not override this rule. This observation invalidates the hypothesis that `v2` or `generated` directories alone determine ownership. 

**Unresolved Alternative:**  
The example does not address whether `v2` directories (condition **d**) could map to a different team in other contexts. Further observations are needed to confirm if `v2` has a distinct team mapping.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that when a directory component is exactly `v2`, the team is `@example/sdk-tooling`. This is supported by the example path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`, where the presence of `v2` in the directory hierarchy directly maps to the correct label. 

**Skill:**  
If any directory component in the path is exactly `v2`, the team is `@example/sdk-tooling`. This is the first condition evaluated, overriding other potential rules like `sdk/tests/` (quality) or `payments` (payments). The example confirms this mapping, though the exact condition ordering (e.g., `v2` > `tests` > `payments`) remains untested for other paths. 

**Unresolved Alternative:**  
The rule for `v2` might not apply universally, but the example confirms its validity in this context. Other paths with `v2` may require further validation.
</trajectory_skill>

<trajectory_skill id="H03">


The observation establishes that paths starting with `sdk/tests/payments/` (condition **a**) are assigned to `@example/payments`. This aligns with the correct label in the example. However, the rule does not exclude other possibilities for paths under `sdk/tests/` not meeting **a** (e.g., `sdk/tests/otherdir/...`). The skill is provisional and applies only to the observed case. 

**Skill:**  
When a path starts with `sdk/tests/payments/`, the team is `@example/payments`. Other paths under `sdk/tests/` (e.g., `sdk/tests/otherdir/...`) may map to different teams, but this remains untested.
</trajectory_skill>

<trajectory_skill id="H04">


The observations establish that paths under `sdk/src/payments/` (regardless of deeper directories like `v2`) are owned by `@example/payments`. The submitted label `@example/sdk-tooling` was incorrect, confirming that `@example/payments` is the correct team for this path. 

**Skill**: When a path starts with `sdk/src/payments/`, the team is always `@example/payments`, even if other directories (e.g., `v2`, `custom`, or `codecs`) exist. The presence of `v2` does not override this rule. 

**Unresolved Alternative**: If a path includes `v2` but does not start with `sdk/src/payments/`, could it still belong to `@example/sdk-tooling`? The evidence here does not address this scenario.
</trajectory_skill>

<trajectory_skill id="H05">


The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`, overriding other potential conditions like `v2` (condition d). This is confirmed by the correct feedback for the example path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`, where condition b is met first. 

**Skill**: When a path starts with `sdk/tests/`, it is owned by `@example/quality`, even if other conditions (e.g., `v2`) are also true. This precedence ensures consistency in team assignment for test files in the `tests` directory. 

**Unresolved Alternative**: The presence of `v2` (condition d) might suggest a different team (e.g., `@example/sdk-tooling`), but the example shows condition b takes priority. Further observations are needed to confirm if this precedence holds universally. 

**Guidance**: Prioritize condition b for paths in `sdk/tests/`, as it directly maps to the quality team. Verify if other conditions (like `v2`) are ever evaluated after condition b in practice.
</trajectory_skill>

<trajectory_skill id="H06">


The observations establish that the presence of a directory named `generated` (condition c) can override other conditions, even if a more specific condition like a is also met. In the example, despite the path satisfying condition a (directory after `sdk/src` is `payments`), the presence of `generated` in the path leads to the default team `@example/core` being selected. This suggests that the evaluation order of conditions may prioritize `c` over `a`, or that the default is explicitly tied to `c`. The evidence rules out the possibility that the default is always applied when `c` is present, as the example shows a scenario where `c` is true but the default is used. This indicates that the conditions are structured such that `c` (or its associated logic) is evaluated before `a`, or that the default is triggered when `c` is true regardless of other conditions. 

**Instance-specific guidance**: When a path includes `generated`, prioritize the default team `@example/core` unless explicitly overridden by a higher-priority condition. Unresolved alternative: The evaluation order of conditions may not strictly follow the stated sequence, and further examples are needed to confirm whether `c` consistently takes precedence over `a`.
</trajectory_skill>

<trajectory_skill id="H07">


The observation indicates that when the path includes a directory named `models`, the team is `@example/core`. This aligns with the presence of the `models` directory in the path `sdk/tests/payments/v2/custom/models/refund.test.ts`. 

**Skill**: If the path contains a directory named `models`, the team is `@example/core`. 

**Unresolved Alternative**: The presence of `models` might be part of a broader pattern (e.g., nested directories), but the example confirms that `models` directly maps to `@example/core`. Other conditions (e.g., `payments`, `v2`, or `tests`) do not override this rule in this case. 

**Guidance**: Prioritize checking for `models` directories first, as they directly indicate the `@example/core` team. Further examples would clarify if this pattern holds universally.
</trajectory_skill>

<trajectory_skill id="H08">


Based on the observation H08, the path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies **condition a** (directory after `sdk/tests/` is `payments`). This directly maps to the `@example/payments` team. 

**Skill Induction**:  
Paths under `sdk/tests/payments/` (regardless of subdirectories or filenames) are assigned to `@example/payments` due to **condition a**. While other rules (e.g., `models` directory or `.ts` files) might apply in different contexts, this instance confirms that **condition a takes precedence** when the directory structure matches `sdk/tests/payments/`. 

**Unresolved Alternative**:  
If a path includes both `payments` (via condition a) and `generated` (condition c), the order of evaluation (condition a first) ensures `@example/payments` is still selected. However, this scenario hasn't been tested yet.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that paths starting with `sdk/tests/` (condition b) are consistently assigned to `@example/sdk-tooling`. This is confirmed by the example where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies condition b, leading to the correct label. 

**Skill:**  
Paths beginning with `sdk/tests/` are owned by `@example/sdk-tooling`. This rule is validated by the example, where the presence of `sdk/tests/` in the path directly maps to the team. Other conditions (e.g., `generated`, `v2`, or `models` directories) do not override this assignment due to the ordered evaluation of conditions. 

**Unresolved Alternative:**  
A path could theoretically satisfy both `sdk/tests/` and a `generated` directory, but the ordered evaluation ensures condition b takes precedence. No evidence contradicts this prioritization.
</trajectory_skill>

<trajectory_skill id="H10">


The observation establishes that paths starting with `sdk/tests/` are assigned to the `@example/quality` team. This is supported by the example where the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/core`, confirming that the correct label for such paths is `@example/quality`. 

**Skill:**  
When a path begins with `sdk/tests/`, the owning team is `@example/quality`. This is inferred from the trajectory where the path `sdk/tests/...` was correctly mapped to `@example/quality` (feedback confirmed correctness). However, other possibilities (e.g., overlapping conditions) remain untested.  

**Unresolved Alternative:**  
If a path contains `generated`, `v2`, or `models` directories (conditions c/d/e), the team might still be `@example/sdk-tooling` or `@example/core` in some cases, but this requires further observations.
</trajectory_skill>

<trajectory_skill id="H11">


The observations indicate that when a path starts with `sdk/tests/` (condition b), the correct team is **@example/sdk-tooling**, not **@example/quality** as previously submitted. This rules out the assumption that condition b maps to quality. The presence of `generated` and `models` directories (condition 3) is irrelevant here, as condition b is evaluated first. The filename ending in `.ts` (fact f) also does not affect the outcome. 

**Skill**: If the path begins with `sdk/tests/`, the team is **@example/sdk-tooling**. This is supported by the example where the incorrect submission of **@example/quality** was invalidated, confirming that condition b maps to the tooling team. 

**Unresolved**: The mapping of condition 3 (directories like `generated`, `v2`, or `models`) to other labels remains untested, as no examples in the trajectory trigger this condition.
</trajectory_skill>

<trajectory_skill id="H12">


The observations establish that paths starting with `sdk/tests/` are assigned to `@example/core`. This is confirmed by the correct label for the given path, which satisfies condition **b**. 

**Skill**: If a file path begins with `sdk/tests/`, it belongs to `@example/core`. This is the first condition evaluated, overriding other potential matches. 

**Unresolved Alternative**: While paths in `sdk/tests/payments/` also match condition **a**, the priority of condition **b** ensures `@example/core` is selected. Other conditions (e.g., `generated`, `v2`, or `models`) may apply in different contexts but are secondary here. 

**Instance Guidance**: Prioritize checking if the path starts with `sdk/tests/` first. This rule is validated by the example, but further testing is needed to confirm it holds for all paths under `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H13">


The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/` (condition **b** is true). However, the submitted label `@example/quality` was marked incorrect. This implies the correct team is not associated with condition **b**. 

**Skill Induction:**  
The example demonstrates that condition **b** (path starts with `sdk/tests/`) does not map to `@example/quality`. The presence of `v2` and `models` in the directory structure (conditions **d** and **e**) suggests the file might relate to core SDK infrastructure. However, the first true condition (**b**) overrides lower-priority rules. The feedback rules out `@example/quality`, leaving `@example/sdk-tooling` or `@example/core` as possible correct teams. Without explicit mapping, the correct team remains ambiguous, but the example invalidates the assumption that `@example/quality` is the default for test files. 

**Guidance:**  
- Condition **b** (tests) may map to `@example/sdk-tooling` or `@example/core`, not `@example/quality`.  
- The presence of `v2`/`models` (conditions **d**/**e**) might indicate `@example/core`, but this depends on condition priority.  
- The example rules out `@example/quality` for test files, suggesting alternative team ownership.  

**Unresolved Alternative:**  
The correct team could be `@example/sdk-tooling` (tooling for tests) or `@example/core` (core SDK infrastructure). Further observations are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H14">


The observation indicates that the path "sdk/src/payments/v1/generated/models/refund.ts" satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This condition takes precedence over other rules, including the presence of `generated` (condition c), because conditions are evaluated in order. The correct team should be `@example/payments`, but the submitted label `@example/sdk-tooling` was incorrect. This highlights that **condition a** overrides other factors when met, and the presence of `generated` or `models` directories does not alter the team assignment in this case.

**Skill:**  
When a path starts with `sdk/src/payments/` (condition a), the team is always `@example/payments`, regardless of deeper directories like `generated`, `models`, or `v2`. This rule applies even if other conditions (e.g., condition c) are also satisfied. The order of evaluation ensures condition a takes precedence.  

**Unresolved Alternative:**  
If a path meets both condition a and condition c (e.g., `sdk/src/payments/generated/file.ts`), the team remains `@example/payments`. However, this case does not provide evidence about how overlapping conditions (e.g., a and c) interact beyond the current example.
</trajectory_skill>

<trajectory_skill id="H15">


The observations establish that when a file path contains directories like `generated`, `v2`, or `models` (facts c, d, e), it maps to `@example/sdk-tooling`. However, in the example, the correct label is `@example/core`, suggesting that none of the conditions were met. This contradicts the presence of fact a (directory after `sdk/src` is `payments`). The evidence rules out the possibility that condition a directly maps to `@example/payments` in this case. The unresolved alternative is that the conditions may prioritize other facts (e.g., f) or the default applies despite a being true. 

**Skill:**  
If a file path includes `generated`, `v2`, or `models` (facts c, d, e), it is assigned to `@example/sdk-tooling`. However, if none of the conditions (a, b, c, d, e) are met, the default `@example/core` is used. The example shows that even with fact a true, the default may override, indicating potential ambiguity in condition prioritization.
</trajectory_skill>

<trajectory_skill id="H16">


The observation indicates that the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/sdk-tooling`. The correct team is `@example/quality` because the path starts with `sdk/tests/` (condition **b**), which maps to `@example/quality`. 

**Skill:**  
Paths starting with `sdk/tests/` (condition **b**) are always assigned to `@example/quality`, regardless of other directories (e.g., `generated`, `v2`). This overrides conditions **c**, **d**, or **e**. The user's submission mistakenly applied condition **c** (generated directory) instead of **b**. 

**Unresolved Alternative:**  
While `generated` directories (condition **c**) typically map to `@example/sdk-tooling`, this example confirms that **b** takes precedence. Future cases must prioritize **b** over other conditions when applicable.
</trajectory_skill>

<trajectory_skill id="H17">


The observation shows that the path `sdk/src/orders/v2/custom/models/dispatch.py` was incorrectly labeled as `@example/sdk-tooling`. The correct label must be `@example/core`, as the conditions for `@example/sdk-tooling` (directories `v2` or `models`) are met, but the feedback rules out the submitted label. This suggests that the presence of `v2` or `models` in the path maps to `@example/core`, not `@example/sdk-tooling`. 

**Skill**:  
When a file path contains directories named `v2` or `models` at any depth, the team is `@example/core`. This is supported by the example where the path included both `v2` and `models`, and the correct label was determined to be `@example/core` despite the initial submission of `@example/sdk-tooling`.  

**Unresolved Alternative**:  
The mapping of `v2`/`models` to `@example/core` could also be influenced by the filename ending in `.py` (fact `f`), but the feedback explicitly rules out `@example/sdk-tooling`, leaving `@example/core` as the only viable option. Further observations are needed to confirm this pattern.
</trajectory_skill>

<trajectory_skill id="H18">


The observations indicate that when a file path contains directories named `generated`, `v2`, or `models` (regardless of their position in the path), the team is consistently labeled as `@example/sdk-tooling`. This overrides other conditions like being in `payments` or `tests`. The example path includes both `v2` and `generated`, triggering the `sdk-tooling` label despite the `payments` directory. This suggests a prioritization of `generated`, `v2`, or `models` over other structural cues. 

**Skill:**  
If any directory component in the path is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`. Otherwise, check if the path is in `payments` under `sdk/src` or `sdk/tests` (assign `@example/payments`), or if it starts with `sdk/tests` (assign `@example/quality`). If none apply, default to `@example/core` if the filename ends with `.py`.  

**Unresolved Alternative:**  
The presence of `v2` and `generated` might not always indicate `sdk-tooling`, but the example confirms this pattern. Future cases with similar directory components should be tested to validate consistency.
</trajectory_skill>

<trajectory_skill id="H19">


The observations establish that when none of the specified conditions (a-f) are met, the default team "@example/sdk-tooling" is applied. The incorrect submission of "@example/core" for the path "sdk/src/orders/v1/custom/codecs/dispatch_codec.ts" confirms that the default is the correct label here. This rules out the possibility of using other labels in this specific case. However, alternative explanations exist for paths that might meet different conditions (e.g., a "generated" directory or a "models" directory), but this instance does not support those scenarios. 

**Skill for future cases**:  
If a file path does not match any of the conditions (a-f), default to "@example/sdk-tooling". Avoid assuming other teams unless specific directories like `generated`, `v2`, or `models` are present.  

**Instance-specific guidance**:  
- The absence of `payments`, `tests`, `generated`, `v2`, or `models` in the path hierarchy triggers the default.  
- Unresolved alternative: If a path contains `v1` (as in this case), it does not inherently assign a team, but could imply versioning context.  

**Trajectory ID**: H19
</trajectory_skill>

<trajectory_skill id="H20">


The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated as follows:

1. **Condition a**: Fails because the directory after `sdk/src/` is `orders`, not `payments`.  
2. **Condition b**: Fails because the path starts with `sdk/src/`, not `sdk/tests/`.  
3. **Condition c**: Succeeds because the directory `generated` appears in the path.  

The rules map **condition c** (presence of `generated`, `v2`, or `models` in any directory) to the team `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect, confirming the correct team is **@example/sdk-tooling**.  

**Skill Induction**:  
Observations show that paths containing `generated` (condition c) are assigned to `@example/sdk-tooling`. This rules out `@example/payments` for such paths. However, other conditions (e.g., `models` or `v2`) might also map to this team, requiring further validation. The example path satisfies condition c, so the team is definitively `@example/sdk-tooling`.  

**Guidance**: Prioritize condition c (directories like `generated`, `v2`, or `models`) for `@example/sdk-tooling`. Avoid mapping `payments`-related paths to this team unless condition a is explicitly met.
</trajectory_skill>