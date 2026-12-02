<trajectory_skill id="H01">


The observations establish that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments`. This is confirmed by the example where the path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` satisfies condition **a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), leading to the correct label. 

**Unresolved alternative**: While condition **d** (directory `v2`) is also true in this path, it does not override **a** because conditions are evaluated in order. Future cases with conflicting conditions (e.g., `sdk/src/payments/generated/file.py`) may require testing whether **a** still takes precedence over **c**. 

**Guidance**: Prioritize **a** for paths containing `sdk/src/payments/` or `sdk/tests/payments/`. Use **b** for paths starting with `sdk/tests/`, and evaluate **c/d/e** only if **a** and **b** are false.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that the presence of a directory named `v2` (condition d) triggers the `@example/quality` team, even when other conditions like `a` (payments directory) are also true. This prioritizes `d` over `a` in the evaluation order. The example confirms that `v2` directories override `payments` directories in team assignment. However, this does not rule out alternative explanations, such as other directory names (e.g., `generated`, `models`) or file types (e.g., `.py`) being prioritized in different contexts. The skill is instance-specific and relies on the observed order of conditions. 

**Skill:**  
When a path contains a directory named `v2` (condition d), the team is `@example/quality`, overriding other conditions like `a` (payments directory). This is confirmed by the example where `v2` was present. However, other directory names (e.g., `generated`, `models`) or file types (e.g., `.py`) might also influence team assignment in different cases.
</trajectory_skill>

<trajectory_skill id="H03">


The observation H03 shows that when the path starts with `sdk/tests/payments/` (condition **a**), the correct team is **@example/payments**, not **@example/quality**. This rules out the possibility that condition **a** maps to **@example/quality**. The example establishes that **condition a** directly corresponds to the **payments** team. However, it does not provide evidence about how conditions **b**, **c**, **d**, or **e** map to other labels. Future cases involving paths matching **b** (e.g., `sdk/tests/...`) may require further analysis to determine if they map to **@example/quality** or another team. 

**Skill:**  
If the path starts with `sdk/tests/payments/` (condition **a**), the team is **@example/payments**. This is confirmed by observation H03, where the correct label was **@example/payments**, but the submitted **@example/quality** was incorrect.  
**Unresolved:** The mapping of conditions **b**, **c**, **d**, and **e** to labels remains untested.
</trajectory_skill>

<trajectory_skill id="H04">


The observation indicates that the path `sdk/src/orders/v1/generated/models/dispatch.py` was incorrectly labeled as `@example/sdk-tooling`. The correct team is the default `@example/core`, as the path contains `generated` and `models` (facts c and e), but does not satisfy conditions a (payments directory) or b (tests directory). This suggests that the presence of `generated`, `v2`, or `models` directories does not automatically map to `@example/sdk-tooling` but instead triggers the default team when other conditions fail. 

**Skill:**  
If a path includes `generated`, `v2`, or `models` directories (facts c, d, e) and does not meet conditions a (payments directory) or b (tests directory), the default team `@example/core` is used. This is supported by the example where the submitted label `@example/sdk-tooling` was incorrect, confirming the default applies.  

**Unresolved Alternative:**  
The mapping of `generated`, `v2`, or `models` to `@example/sdk-tooling` might still be valid in other contexts, but this example rules out that association for paths lacking payments or tests directories.
</trajectory_skill>

<trajectory_skill id="H05">


The observations establish that paths starting with `sdk/tests/` are consistently assigned to the `@example/quality` team. This aligns with the rule that condition **b** (path starts with `sdk/tests/`) maps to `@example/quality`. 

**Unresolved alternatives**:  
- While paths meeting **c**, **d**, or **e** (e.g., `generated`, `v2`, `models`) could override other conditions, the order of evaluation ensures **b** takes precedence. However, no examples exist where **b** and **c/d/e** overlap, so this remains untested.  
- The absence of `.py` files in the example (fact **f**) does not affect the current rule, but future cases involving `.py` files may require additional validation.  

**Guidance**: Prioritize **b** for `sdk/tests/` paths. If **b** is false, evaluate **c/d/e** next. Default to `@example/core` if none apply.  

**Instance-specific skill**:  
Paths beginning with `sdk/tests/` are assigned to `@example/quality` (confirmed by H05). Other conditions (e.g., `generated`, `v2`, `models`) are secondary and only apply if **b** is false.
</trajectory_skill>

<trajectory_skill id="H06">


The observation establishes that when a directory component is `v2`, the team is `@example/sdk-tooling`. This aligns with the example where the path `sdk/src/payments/v2/custom/models/refund.py` triggered the correct label. The presence of `v2` in the directory hierarchy overrides other conditions like `a` (payments directory) due to the evaluation order. 

**Unresolved Alternative**: The example does not clarify whether `v2` is a standalone condition or part of a broader rule. However, the evidence rules out `@example/payments` as the correct label for this instance, confirming `@example/sdk-tooling` as the valid team. 

**Instance-Specific Guidance**: Prioritize checking for `v2` in the directory path before evaluating other conditions like `a` (payments directory). This ensures `@example/sdk-tooling` is correctly assigned for paths containing `v2`.
</trajectory_skill>

<trajectory_skill id="H07">


The observation indicates that the path `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition **a** (the directory after `sdk/tests/` is `payments`). This directly maps to the team `@example/payments`. However, the submitted label `@example/sdk-tooling` was incorrect, confirming that **condition a takes precedence over other conditions** (like `c`, `d`, or `e`). 

**Skill**: When a path starts with `sdk/tests/payments/`, the team is always `@example/payments`, regardless of deeper directories (e.g., `v2`, `models`). The presence of `generated`, `v2`, or `models` in subdirectories does not override this rule. 

**Unresolved Alternative**: Could there be a scenario where `v2` or `models` in subdirectories override `payments`? The current evidence rules this out, as condition **a** is evaluated first.
</trajectory_skill>

<trajectory_skill id="H08">


The path `sdk/src/payments/v2/generated/models/refund.py` meets **condition a**, as the directory immediately after `sdk/src/` is `payments`. This directly maps to the team `@example/payments`. The submitted label `@example/core` is incorrect because condition a is satisfied first, overriding other possibilities. 

**Skill Induction**:  
Observations establish that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are owned by `@example/payments`. While the presence of `generated`, `v2`, or `models` directories (conditions c/d/e) might suggest other teams, **condition a takes precedence** when met. Feedback rules out `@example/core` for this path, confirming `@example/payments` as the correct team. Unresolved: Could nested `payments` directories (e.g., `payments/payments/`) create ambiguity? Trajectory H08 confirms `@example/payments` is valid for this case.
</trajectory_skill>

<trajectory_skill id="H09">


The observation shows that the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` meets **condition b** (starts with `sdk/tests`) but the submitted label `@example/sdk-tooling` was incorrect. This implies that **condition b alone does not map directly to `@example/sdk-tooling`**. Further analysis reveals that the path contains **`v2`** (condition d), which may override the default mapping. The correct team likely depends on **condition d** (presence of `v2`), suggesting a priority rule where **`v2`-related paths are assigned to `@example/quality`**. 

**Provisional Skill**:  
If a path starts with `sdk/tests` (condition b) and contains `v2` (condition d), the team is `@example/quality`. Condition b alone does not determine the team; other conditions (like `v2`) take precedence.  

**Unresolved Alternative**:  
It remains unclear whether `v2` always maps to `@example/quality` or if other factors (e.g., filename extensions) could override it. Further examples are needed to confirm this pattern.  

**Instance Guidance**:  
Prioritize checking for `v2` (condition d) in paths under `sdk/tests` to determine ownership. Avoid assuming `@example/sdk-tooling` for such paths unless no other conditions apply.
</trajectory_skill>

<trajectory_skill id="H10">


The file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, satisfying **condition b**. According to the prioritized rules, this is the first true condition. Assuming **condition b maps to `@example/quality`** (as tests typically fall under quality assurance), the correct team is **`@example/quality`**. The user's submission of `@example/core` was incorrect, confirming this mapping. 

**Skill Induction:**  
Observations show that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. This aligns with the role of test files in quality assurance. However, the presence of `generated` or `v2` directories (conditions c/d) could also suggest `@example/sdk-tooling`, but condition b takes precedence. Future cases with `sdk/tests/` should default to `@example/quality` unless overridden by higher-priority conditions. Unresolved: Could `generated/v2` directories in test paths still belong to `@example/sdk-tooling`? Trajectory ID H10 rules out `@example/core` for this case.
</trajectory_skill>

<trajectory_skill id="H11">


The observation indicates that the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` contains the directory `generated`, which triggers condition **c**. According to the rules, this maps to the team **@example/quality**. The submitted label **@example/payments** was incorrect, confirming that **generated** directories are assigned to quality. 

**Skill:**  
If any directory component in the path is exactly `generated`, the file belongs to **@example/quality**. This is supported by trajectory H11, where the presence of `generated` in the path directly correlates with the correct label. 

**Unresolved Alternative:**  
While the example rules out `@example/payments` for this path, other paths with `generated` might still require validation against additional conditions (e.g., `v2` or `models`). However, the current evidence confirms `generated` → quality.
</trajectory_skill>

<trajectory_skill id="H12">


The observation confirms that when a path meets condition **a** (i.e., starts with `sdk/src/payments/` or `sdk/tests/payments/`), the correct team is `@example/payments`. The submitted label `@example/quality` was incorrect, ruling out that option for this case. 

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the team is `@example/payments`. This is supported by the example where the path `sdk/src/payments/v2/generated/models/refund.ts` satisfies **a** and the correct label is `@example/payments`. Other conditions (e.g., `generated`, `v2`, or `models` directories) are irrelevant when **a** is true.  

**Unresolved Alternative:**  
While the example confirms **a** → `@example/payments`, there may be edge cases where **a** is true but the file belongs to a different team (e.g., if `payments` is a subdirectory of another module). However, the rules explicitly prioritize **a** over other conditions, so this remains an open question.
</trajectory_skill>

<trajectory_skill id="H13">


The team owning the file `sdk/src/payments/v1/generated/models/refund.py` is **@example/sdk-tooling**. This is determined by the presence of the directory `generated` (fact **c**) in the path, which triggers the first condition in the evaluation order. 

### Skill Induction
Observations establish that **any occurrence of directories `generated`**, `v2`, or `models` (at any depth) **or a `.py` filename** (fact **c, d, e, f**) directly maps to the **@example/sdk-tooling** team. This overrides other conditions like `payments` (fact **a**) or `tests` (fact **b**), as the evaluation order prioritizes **c, d, e, f** first. 

The example confirms that even when a path satisfies **a** (e.g., `sdk/src/payments/`), the presence of **c** (e.g., `generated`) takes precedence, assigning the label **@example/sdk-tooling**. 

**Unresolved Alternative**: Could the presence of `payments` (fact **a**) ever override **c, d, e, f**? The example rules this out, but further observations would be needed to confirm. 

**Guidance**: Prioritize checking for `generated`, `v2`, `models`, or `.py` in the path before evaluating `payments` or `tests` directories.
</trajectory_skill>

<trajectory_skill id="H14">


The observations establish that when a path starts with `sdk/tests/`, the team is `@example/sdk-tooling`. This is confirmed by the example where the path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` was correctly labeled as `@example/sdk-tooling`. 

**Skill Induction**:  
If a file path begins with `sdk/tests/`, the team is `@example/sdk-tooling`. This overrides other conditions like `a` (payments directory) due to the ordered evaluation. While the path also satisfies condition `a`, the earlier evaluation of condition `b` determines the label. This suggests that `b` takes precedence in this context. Unresolved: Whether other paths under `sdk/tests/` (e.g., `sdk/tests/models/...`) might also map to `@example/sdk-tooling` or another team.
</trajectory_skill>

<trajectory_skill id="H15">


The observation establishes that a file in `sdk/src/orders/v1/...` (not directly under `payments`) is labeled `@example/payments`. This suggests that the team ownership rule for `sdk/src/` paths may not strictly depend on the immediate directory after `sdk/src/` being `payments` (condition **a**), but instead relies on deeper contextual factors, such as the presence of `v1` or other directory structures. However, the rules explicitly state that **a** requires the directory immediately after `sdk/src/` to be `payments`, which is not the case here. This contradiction implies that the example's correct label may stem from an untested rule or a misinterpretation of the conditions. The evidence rules out **a**, **b**, and **c/d/e** (as none apply), leaving **f** (filename ending in `.py`) as the only true condition, but **f** is not mapped to a team in the given structure. Thus, the correct label `@example/payments` remains unexplained by the provided rules, highlighting an unresolved ambiguity. 

**Skill:**  
Files in `sdk/src/` paths with `.py` extensions (e.g., `v1`, `custom`, `codecs`) are tentatively mapped to `@example/payments`, even if they do not satisfy condition **a**. This observation rules out direct dependency on `payments` directory placement but introduces an untested pattern for `sdk/src/` files. Alternative explanations, such as deeper directory hierarchies or filename conventions, may also apply.
</trajectory_skill>

<trajectory_skill id="H16">


The example path `sdk/tests/payments/v2/custom/models/refund.test.ts` starts with `sdk/tests/`, satisfying **condition b**. However, the submitted label `@example/payments` (derived from **condition a**) was marked incorrect. This implies **condition b** takes precedence over **condition a** in the evaluation order. 

**Skill Induction**:  
Paths starting with `sdk/tests/` (condition b) override the module determination from `sdk/src/payments/` (condition a). This aligns with the example where the correct team is `@example/quality` (unspecified mapping but inferred from feedback). The order of conditions is critical: **b > a > (c/d/e)**. 

**Unresolved Alternative**: The mapping between conditions and labels (e.g., condition b → `@example/quality`) requires explicit rules, which are not provided. Feedback from this instance rules out `@example/payments` for this path but does not confirm the correct label.
</trajectory_skill>

<trajectory_skill id="H17">


The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains the directory `generated`, which matches condition **c**. According to the rules, condition **c** (a directory component is `generated`) maps to the team `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, confirming that **generated** directories belong to `@example/sdk-tooling`. 

**Skill**:  
When a directory component is `generated`, the team is `@example/sdk-tooling`. This is supported by the example where the presence of `generated` in the path invalidated the submitted `@example/quality` label. However, other conditions (e.g., `payments` or `tests`) could override this if present.
</trajectory_skill>

<trajectory_skill id="H18">


The observation H18 demonstrates that paths containing directories named `generated`, `v2`, or `models` (e.g., `generated/models/dispatch.ts`) are mapped to `@example/core`. This aligns with the third condition (c/d/e) being evaluated after a and b, which are false in this case. 

**Skill:**  
When a file path includes a directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/core`, **unless** the path meets condition a (payments) or b (tests) first. This pattern is validated by H18, but other scenarios (e.g., `generated` in non-core contexts) remain untested. 

**Unresolved Alternative:**  
Could `generated` directories in non-core paths (e.g., `sdk/src/payments/generated/...`) still map to `@example/core`? The current evidence does not clarify this.
</trajectory_skill>

<trajectory_skill id="H19">


The observations establish that paths containing directories named `generated`, `v2`, or `models` (at any depth) are assigned to `@example/sdk-tooling`. This is supported by the example where the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies the condition due to the presence of `v2` and `generated`. 

**Skill:**  
If a path includes any of the directories `generated`, `v2`, or `models` at any depth, the team is `@example/sdk-tooling`. This rule overrides other conditions due to the evaluation order. 

**Unresolved Alternative:**  
There may be edge cases where multiple conditions apply (e.g., a path under `sdk/src/payments` also containing `generated`), but the evaluation order ensures the first true condition (e.g., `generated`) takes precedence. Feedback from additional observations would clarify such scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that when a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the team is **@example/payments**. This is confirmed by the example where the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` meets condition **a** and the correct label is assigned. 

**Skill**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This rule is validated by the example (H20). Other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`, or `.py` files) remain untested in this context, so their mappings are unresolved. 

**Instance-specific guidance**: Prioritize condition **a** for paths in `sdk/src/payments/` or `sdk/tests/payments/`. For paths in `sdk/tests/`, use condition **b**. For paths containing `generated`, `v2`, or `models` directories, apply condition **c/d/e**. Default to **@example/core** if none apply. 

**Unresolved alternatives**: The example does not clarify whether `sdk/tests/payments/` files fall under **@example/quality** or **@example/payments**, leaving this ambiguity.
</trajectory_skill>