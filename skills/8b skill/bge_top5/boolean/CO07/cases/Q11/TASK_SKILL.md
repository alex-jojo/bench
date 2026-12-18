<trajectory_skill id="H05">


**Skill:**  
When a file path contains the directory component `generated`, it is owned by `@example/payments`. This is supported by the observation where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` (containing `generated`) was correctly labeled as `@example/payments`.  

**Unresolved Alternatives:**  
- The presence of `generated` might not always map to `@example/payments`; other paths with `generated` could belong to different teams.  
- The example does not clarify how other conditions (e.g., `a`, `b`, `d`, `e`, `f`) interact with the team assignment, leaving ambiguity about their mappings.  

**Guidance:**  
Prioritize `generated` directories for `@example/payments` unless additional context (e.g., deeper directory structure) suggests otherwise. Verify with further examples to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H08">


The example path "sdk/tests/orders/v2/generated/models/dispatch.test.ts" satisfies condition **b** (path starts with `sdk/tests/`) and condition **c** (contains `generated`), **d** (`v2`), and **e** (`models`). However, the correct label was submitted as `@example/payments`, which implies a discrepancy. This suggests that **condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) must be true, but the path does not meet this criterion. This contradiction indicates an untested possibility: perhaps the rule for **a** allows for deeper nesting or alternative interpretations (e.g., `payments` appearing in a subdirectory of `orders`). The evidence rules out a direct mapping of the three conditions to the labels as initially assumed, leaving room for alternative interpretations in future cases. 

**Skill for Future Cases:**  
If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, it may belong to `@example/payments` despite the immediate directory not being `payments`. This requires re-evaluating the `a` condition's scope.
</trajectory_skill>

<trajectory_skill id="H15">


The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. The submitted label `@example/quality` was incorrect. 

**Skill Induction**:  
Observations show that paths under `sdk/tests/payments/` (condition a) consistently map to `@example/payments`, even when other components like `generated` or `v1` exist. However, the presence of `generated` (condition c) or `v2` (condition d) may complicate classification, as these could belong to tooling or quality teams. This case rules out `@example/quality` for paths matching condition a, but alternative explanations (e.g., `generated` files under payments) remain untested.  

**Guidance**:  
Prioritize condition a for paths starting with `sdk/tests/payments/`. If condition a is true, use `@example/payments` unless other conditions (e.g., `generated`) suggest a different team. Unresolved: Whether `generated` directories under payments always belong to `@example/sdk-tooling` or `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H16">


The path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the `@example/payments` team. The submitted label `@example/sdk-tooling` was incorrect, confirming that condition **a** takes precedence. 

**Skill:**  
When the path starts with `sdk/tests/payments/`, the team is `@example/payments`. This is supported by observation H16, where the path meets condition **a**, and the correct label is `@example/payments`, ruling out other possibilities.  

**Unresolved Alternative:**  
While condition **b** (path starts with `sdk/tests/`) could also apply, the specific `payments` directory in this case explicitly triggers condition **a**, making it the definitive rule.
</trajectory_skill>

<trajectory_skill id="H18">


The observation indicates that the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` was incorrectly labeled as `@example/sdk-tooling`. Evaluating the conditions:

1. **Condition a** fails (no `payments` directory immediately after `sdk/src/`).  
2. **Condition b** fails (path does not start with `sdk/tests/`).  
3. **Condition c** is true (`generated` appears in the path).  

Under the rules, **condition c** maps to `@example/quality`, but the submitted label was `@example/sdk-tooling`. This rules out the possibility that `generated` directories always belong to `@example/sdk-tooling`.  

**Skill**:  
If a path contains a directory named `generated`, the team is `@example/quality` (confirmed by this instance). However, alternative explanations (e.g., `generated` directories belonging to other teams) remain untested.  

**Unresolved**:  
The presence of `v1` or `codecs` in the path could influence team ownership, but this example does not provide evidence. The mapping of `generated` to `@example/quality` is supported here but not universally validated.
</trajectory_skill>