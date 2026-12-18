<trajectory_skill id="H04">


The observation indicates that the file path `sdk/src/orders/v2/generated/models/dispatch.ts` was incorrectly labeled as `@example/quality`. The correct team should be determined by evaluating the conditions:

1. **Condition 1 (b)**: The path does not start with `sdk/tests/` → **false**.  
2. **Condition 2 (a)**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
3. **Condition 3 (c/d/e/f)**: The path contains `generated` (directory component) → **true**.  

The first true condition is **c** (directory component is `generated`), which maps to the `@example/sdk-tooling` team. The submitted label `@example/quality` is incorrect because the file resides in a directory (`generated`) typically associated with tooling infrastructure, not quality assurance.  

**Skill**:  
When a path includes a directory named `generated`, `v2`, or `models`, or ends with `.py`, it belongs to `@example/sdk-tooling`. This is supported by the presence of `generated` in the path, which satisfies condition c. The incorrect assignment to `@example/quality` rules out that label for this case.  

**Unresolved Alternative**:  
If the file were in a `tests/` directory (satisfying condition b), it would map to `@example/quality`, but this is not the case here.
</trajectory_skill>

<trajectory_skill id="H08">


The path `sdk/tests/orders/v1/generated/models/test_dispatch.py` meets **condition b** (starts with `sdk/tests/`), which maps to the **@example/quality** team. The submitted label `@example/sdk-tooling` was incorrect. 

**Skill Induction:**  
Observations show that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. The presence of `generated` (condition c) or `models` (condition e) in the path does not override this rule since condition b is evaluated first. This rules out the possibility that `@example/sdk-tooling` is the default for such paths. Future cases with `sdk/tests/` prefixes should default to `@example/quality` unless another condition (e.g., `generated`/`models`) explicitly applies.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that when a path starts with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), the team is **@example/payments**. This is confirmed by the example where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` satisfies condition **a** and maps to the correct label. 

**Unresolved alternative**: While conditions **c** (generated) and **d** (v2) are present in the path, they do not override condition **a** because the evaluation stops at the first true condition. This suggests that **a** takes precedence even if other directories like `generated` or `v2` exist. However, this does not rule out the possibility that other paths with `generated` or `v2` might still fall under different teams if they meet other conditions. 

**Guidance**: Prioritize condition **a** for paths under `sdk/tests/payments/`. If uncertain, check if the directory after `sdk/tests/` is `payments` before considering other factors.
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that paths matching condition **a** (directories immediately following `sdk/tests/` or `sdk/src/` being exactly `payments`) are assigned to `@example/payments`. This is confirmed by the correct submission for the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py`, which satisfies **a**. 

**Instance-specific guidance**:  
- **Condition a** takes precedence over other conditions (e.g., `generated`, `v1`, or `models` directories) when evaluating ownership.  
- **Unresolved alternative**: If a path satisfies both **a** and **b** (e.g., `sdk/tests/payments/...`), **a** still overrides **b**. However, no example exists to confirm this edge case.  

**Skill for future cases**:  
When a path starts with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), assign it to `@example/payments`. Other conditions (e.g., `generated`, `v2`, or `models`) are irrelevant unless **a** is not satisfied.
</trajectory_skill>

<trajectory_skill id="H15">


The observation establishes that paths matching **condition a** (directories immediately after `sdk/src/` or `sdk/tests/` being `payments`) are consistently mapped to `@example/payments`. This aligns with the example path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`, which satisfies **a** and defaults to `@example/payments` despite also satisfying **b** (starting with `sdk/tests/`). 

**Skill**:  
When a path’s directory structure includes `sdk/tests/payments/` (or `sdk/src/payments/`), the team is `@example/payments` (condition **a**). This overrides other conditions like **b** due to evaluation order. However, paths meeting **b** (starting with `sdk/tests/`) without **a** may map to different teams (e.g., `@example/quality`), but this remains untested. The example confirms **a** → `@example/payments`, but other condition mappings (e.g., **b** → `@example/quality`, **c/d/e** → `@example/sdk-tooling`, or **f** → `@example/core`) require further validation. 

**Guidance**:  
Prioritize **a** for `payments`-related paths. For `sdk/tests/` paths not under `payments`, evaluate **b** next. Unresolved: Whether **b** maps to `@example/quality` or another team.
</trajectory_skill>