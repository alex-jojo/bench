<trajectory_skill id="H03">


**Skill:**  
Observation H03 confirms that paths starting with `sdk/tests/` (condition **b**) are assigned to `@example/quality`. This establishes a direct mapping for condition **b**, but does not rule out alternative mappings for other conditions (e.g., **c**, **d**, **e**, or **f**) in different contexts. Further examples are required to validate the full condition-label relationship.  

**Instance-Specific Guidance:**  
- **Condition b** (`sdk/tests/`) is reliably linked to `@example/quality` based on H03.  
- **Unresolved alternatives:** The example does not address how conditions **a**, **c**, **d**, **e**, or **f** map to labels, leaving their assignments untested.  
- **Caveat:** A single observation cannot confirm universal rules; additional trajectories are needed for robust skill generalization.  

**Supporting Trajectory:**  
- **H03**: Path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (correct).
</trajectory_skill>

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

<trajectory_skill id="H06">


The observations establish that when a path starts with `sdk/tests/` (condition b), the team is `@example/sdk-tooling`. This is confirmed by the correct submission for H06, where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered condition b. 

**Skill**: If the path starts with `sdk/tests/`, the team is `@example/sdk-tooling`. This is supported by H06. However, if other conditions (e.g., `generated`, `v2`, or `models` directories) are present, they do not override condition b due to its higher priority. 

**Unresolved Alternative**: Could condition 3 (c/d/e) also map to `@example/sdk-tooling` in some cases? The example does not clarify this, so it remains untested.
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