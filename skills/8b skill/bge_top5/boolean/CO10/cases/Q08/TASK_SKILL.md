<trajectory_skill id="H02">


The observation establishes that paths starting with `sdk/tests/` are consistently assigned to `@example/quality`. This is supported by the example where the path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/quality`. 

**Skill**:  
Paths beginning with `sdk/tests/` are owned by `@example/quality`, as condition **b** (path starts with `sdk/tests/`) is evaluated first and overrides other potential conditions like **a** (payments directory) or **c** (generated). This rule holds unless a higher-priority condition (e.g., **c** or **d**) is explicitly checked first in future cases. 

**Unresolved Alternative**:  
If a file in `sdk/tests/` also resides in a `generated` directory, it might ambiguously satisfy both **b** and **c**. However, since **b** is evaluated first, it remains the dominant rule. This does not rule out the possibility of future exceptions where **c** could override **b** if reordered in the condition hierarchy. 

**Guidance**:  
Prioritize condition **b** for all `sdk/tests/` paths. Validate that no other condition (e.g., **c**) is checked before **b** in future cases, as this could alter the outcome.
</trajectory_skill>

<trajectory_skill id="H08">


The observation H08 provides a path that satisfies condition **a** (starts with `sdk/src/payments/`), which maps to the team `@example/payments`. The incorrect submission of `@example/core` was ruled out by feedback, confirming the correct team is `@example/payments`. 

**Skill**:  
When a path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This is established by the path `sdk/src/payments/v2/generated/models/refund.py` in H08, which meets condition **a**. Other conditions (e.g., `generated`, `v2`, or `models`) do not override **a** due to its priority in the evaluation order. Unresolved alternative: Could `generated` or `models` directories influence team ownership in nested paths? (Trajectory ID: H08)
</trajectory_skill>

<trajectory_skill id="H11">


The observation shows that the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` includes the directory `generated`, satisfying condition **c**. According to the rules, this maps to the team **@example/quality**. The submitted label **@example/payments** was incorrect, confirming that **@example/quality** is the correct owner here.

### Skill Induction
**Skill:** Paths containing the directory `generated` (at any depth) are owned by **@example/quality**.  
**Evidence:** Trajectory H11 explicitly rules out **@example/payments** for paths with `generated`, confirming the mapping.  
**Unresolved Alternative:** If a path includes both `generated` and `models`, which condition takes precedence? The rules prioritize condition **c** over **e**, but this requires further testing.  
**Guidance:** Always check for `generated` first, as it directly maps to quality. Other conditions (e.g., `models`, `v2`) are secondary unless `generated` is absent.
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

<trajectory_skill id="H20">


The observations establish that when a path starts with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. This is confirmed by the example where the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a**, leading to the correct label. 

**Instance-specific guidance**:  
- **Condition a** takes precedence if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- **Other conditions** (e.g., `generated`, `v2`, `models`) are irrelevant if **a** is met first.  
- **Unresolved alternative**: If a path includes both `payments` and `generated` directories, **a** would still override unless `generated` appears earlier in the path (e.g., `sdk/src/generated/payments/...`).  

**Skill for future cases**:  
If a path begins with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. Other conditions (e.g., `generated`, `v2`, `models`) are not evaluated unless **a** is false.
</trajectory_skill>