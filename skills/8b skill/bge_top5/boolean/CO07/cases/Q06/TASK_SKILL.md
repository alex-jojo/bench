<trajectory_skill id="H03">


The observation establishes that paths starting with `sdk/tests/` and containing a `models` directory are assigned to `@example/payments`. This aligns with the example path `sdk/tests/orders/v1/custom/models/test_dispatch.py`, where the presence of `models` in the directory structure triggers the team assignment. 

**Skill:**  
If a file path starts with `sdk/tests/` and includes a directory named `models`, the owning team is `@example/payments`.  

**Unresolved Alternative:**  
The rule might also apply to paths in `sdk/src/payments/` (condition a), but the example does not confirm this. The current evidence only supports the `models` directory in `sdk/tests/` paths.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that when a file path does not meet conditions **a** (payments directory), **b** (tests path), or **c** (generated directory), the default label **@example/quality** is applied. This is supported by the example where the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` meets none of these conditions, yet the correct label is **@example/quality**. 

**Unresolved Alternative**: The presence of `v2` in the path (condition **d**) could suggest a different mapping, but the example’s feedback confirms the default label, ruling out any direct association between **d** and the label in this case. 

**Guidance**: Prioritize conditions **a**, **b**, and **c** in order. If none apply, default to **@example/quality**.
</trajectory_skill>

<trajectory_skill id="H08">


The example path "sdk/tests/orders/v2/generated/models/dispatch.test.ts" satisfies condition **b** (path starts with `sdk/tests/`) and condition **c** (contains `generated`), **d** (`v2`), and **e** (`models`). However, the correct label was submitted as `@example/payments`, which implies a discrepancy. This suggests that **condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) must be true, but the path does not meet this criterion. This contradiction indicates an untested possibility: perhaps the rule for **a** allows for deeper nesting or alternative interpretations (e.g., `payments` appearing in a subdirectory of `orders`). The evidence rules out a direct mapping of the three conditions to the labels as initially assumed, leaving room for alternative interpretations in future cases. 

**Skill for Future Cases:**  
If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, it may belong to `@example/payments` despite the immediate directory not being `payments`. This requires re-evaluating the `a` condition's scope.
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that when the path contains a directory component exactly `v2` (fact d), the team is `@example/payments`. This is based on the example where the path `sdk/src/orders/v2/generated/models/dispatch.ts` included `v2` and was labeled `@example/payments`. 

**Unresolved Alternative**: There may be other conditions (e.g., fact a) that also trigger `@example/payments`, but this example only demonstrates the `v2` (d) condition. The mapping of conditions to teams remains partially inferred, as the example does not cover other potential triggers for the same team. 

**Instance-Specific Guidance**: For paths containing `v2` in any directory level, prioritize `@example/payments` as the owning team. Further validation is needed to confirm if other conditions (like `a`) also map to this team.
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