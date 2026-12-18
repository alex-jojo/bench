<trajectory_skill id="H03">


The path **"sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts"** starts with `sdk/tests/`, satisfying **condition b** (path starts with `sdk/tests/`). This is evaluated first, overriding other conditions like the presence of `generated` or `v2` directories. The team associated with this condition is **@example/quality**. The submitted label **@example/sdk-tooling** was incorrect, as the priority of condition b takes precedence.

**Skill Induction**:  
Observations establish that **condition b** (path starts with `sdk/tests/`) maps to **@example/quality**. The presence of `generated` or `v2` directories (conditions c/d) is secondary unless condition b is false. This rules out the possibility that `generated` directories always map to `@example/sdk-tooling`. Future cases with `sdk/tests/` paths should default to **@example/quality** unless overridden by higher-priority conditions.
</trajectory_skill>

<trajectory_skill id="H08">


The path "sdk/tests/orders/v1/custom/models/test_dispatch.py" starts with `sdk/tests/`, satisfying condition **b**. This directly maps to the team **@example/core**. 

**Skill**:  
When a path begins with `sdk/tests/`, the team is **@example/core** (confirmed by trajectory H08).  
*Unresolved*: Paths meeting conditions **c**, **d**, or **e** may map to other teams (e.g., @example/sdk-tooling or @example/quality), but no examples are provided to clarify this.
</trajectory_skill>

<trajectory_skill id="H09">


The example observation shows that the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` was correctly labeled as `@example/payments`. This implies that the conditions for `@example/payments` are met despite the path not directly matching the `a` condition (which requires `payments` immediately after `sdk/src/` or `sdk/tests/`). The presence of `generated` in the path (fact **c**) and the `sdk/tests/` prefix (fact **b**) may have triggered a priority rule where **b** or **c** maps to `@example/payments`, though this contradicts the initial assumption that **a** uniquely maps to payments. 

**Skill:**  
The trajectory establishes that paths in `sdk/tests/` with `generated` directories (fact **c**) and/or `v2` (fact **d**) may be assigned to `@example/payments`, even if they don't explicitly follow `sdk/tests/payments/`. However, this is an untested possibility, as the example's conditions could also involve a priority rule where **b** or **c** override other conditions. The evidence rules out a direct mapping of **a** to payments in this case, but the exact logic remains ambiguous without explicit condition-to-label mappings. 

**Guidance:**  
Prioritize paths in `sdk/tests/` with `generated` or `v2` directories for `@example/payments`, but verify against other conditions (e.g., **a**) if ambiguity arises. The example suggests that **b** or **c** might indirectly map to payments, but this requires further validation.
</trajectory_skill>

<trajectory_skill id="H10">


The path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This triggers the team `@example/payments`. The submitted label `@example/quality` (condition b) was incorrect because condition a takes precedence. 

**Skill Induction**:  
Observation H10 establishes that paths starting with `sdk/tests/payments/` (condition a) are owned by `@example/payments`, overriding condition b. This rules out the possibility that `@example/quality` is the default for all `sdk/tests/` paths. However, it does not confirm whether other `sdk/tests/` paths (e.g., without `payments/`) fall under `@example/quality` or another team. Future cases must test whether condition b applies when condition a is false.  

**Guidance**: Prioritize condition a over condition b for paths starting with `sdk/tests/payments/`. For other `sdk/tests/` paths, further analysis is needed to determine ownership.
</trajectory_skill>

<trajectory_skill id="H13">


The correct team for the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is **@example/quality**. 

### Reasoning:
1. **Condition b** is evaluated first: the path starts with `sdk/tests/`, which directly triggers the **@example/quality** team. 
2. Although the path contains `generated`, `v2`, and `models` (satisfying conditions c, d, e), these are secondary conditions and do not override condition b. 
3. The user's submission of **@example/core** was incorrect because the path meets condition b, which maps to **@example/quality**.

### Skill Induction:
Observation H13 establishes that paths starting with `sdk/tests/` are assigned to **@example/quality**. This overrides other conditions (like `generated`, `v2`, or `models`) due to the ordered evaluation. While the presence of `generated` or `models` might suggest tooling or model-related teams, the explicit `sdk/tests/` prefix takes precedence. This rules out **@example/core** and **@example/sdk-tooling** in this context. 

**Guidance**: For paths starting with `sdk/tests/`, prioritize **@example/quality**. Unresolved: If a path starts with `sdk/tests/` and contains `generated`, does that imply a different team? The current evidence does not confirm this.
</trajectory_skill>