<trajectory_skill id="H06">


The observation establishes that when the path meets condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), the correct team is `@example/core`. This is confirmed by the example `sdk/src/payments/v1/generated/codecs/refund_codec.ts`, where condition **a** is satisfied, and the correct label is `@example/core`. 

**Untested possibilities**: 
- Condition **b** (path starting with `sdk/tests/`) and condition **c/d/e** (presence of `generated`, `v2`, or `models` directories) could map to other labels (`@example/quality`, `@example/sdk-tooling`), but no evidence is provided in this trajectory to confirm or rule them out. 

**Instance-specific guidance**: 
- Prioritize condition **a** for paths in `sdk/src/payments/` or `sdk/tests/payments/`. 
- For paths not matching **a**, evaluate **b**, **c/d/e**, or default to `@example/payments` if none apply. 

**Skill**: 
If the path is in `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/core`. This is supported by trajectory H06. Other conditions remain untested.
</trajectory_skill>

<trajectory_skill id="H07">


The example observation shows that the path `sdk/tests/payments/v2/custom/models/refund.test.ts` is labeled `@example/core`, which is the default. This implies that none of the three conditions (a, b, or c/d/e) are satisfied. 

**Skill Induction**:  
The trajectory establishes that paths containing `v2` (condition d) do not override other conditions, and the presence of `payments` (condition a) does not trigger the `@example/payments` label. This rules out the possibility that condition a or d directly maps to the default label. The correct label `@example/core` is applied when no explicit conditions are met, even if the path includes `payments` or `v2`. This suggests that the conditions are ordered such that `b` (sdk/tests/) and `a` (payments directory) take precedence over `c/d/e`, but the example's path still fails to meet these due to additional directory layers. Thus, the default applies, and the team ownership depends on the absence of any explicit condition matches.  

**Guidance**:  
- If a path starts with `sdk/tests/` and includes `payments` as the immediate next directory, it maps to `@example/payments`.  
- If a path includes `v2`, `generated`, or `models` at any depth, it maps to `@example/sdk-tooling` unless another condition is met.  
- If none of the conditions apply, default to `@example/core`.  
- Unresolved: The example's path includes `payments` and `v2`, yet the label is `core`, indicating that deeper directory layers may invalidate condition a. Further observations are needed to confirm this.
</trajectory_skill>

<trajectory_skill id="H08">


The observation establishes that when a path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**. This is confirmed by the correct feedback for the input path `sdk/tests/payments/v1/custom/models/refund.test.ts`. 

**Skill**: If the path starts with `sdk/tests/payments/` (condition **a**), the team is **@example/payments**.  
**Unresolved alternative**: Paths in `sdk/tests/payments/` with additional directories (e.g., `v1`, `models`) do not override condition **a**. However, the presence of `generated`, `v2`, or `models` in deeper directories (conditions **c**, **d**, **e**) could conflict if condition **a** is not met first. This case rules out alternative team assignments for the given path.  

**Instance-specific guidance**: Prioritize condition **a** for paths in `sdk/tests/payments/`. Do not assume filenames or deeper directories override this rule.
</trajectory_skill>

<trajectory_skill id="H13">


The provided path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying condition **b** (path starts with `sdk/tests/`). This condition takes precedence over others, mapping to the label **@example/core**. However, the submitted label **@example/quality** was marked incorrect, indicating a discrepancy in the assumed mapping. 

**Skill Induction**:  
The example shows that when a path starts with `sdk/tests/` (condition **b**), it maps to **@example/core**, not **@example/quality**. This rules out the assumption that **@example/quality** is the default for test files. The presence of `v2` and `models` in the path (conditions **d** and **e**) could suggest **@example/sdk-tooling**, but **condition b** overrides this. The correct label for this path is **@example/core**, aligning with the priority of condition **b**.  

**Instance-Specific Guidance**:  
- **Condition b** (path starts with `sdk/tests/`) should map to **@example/core**, not **@example/quality**.  
- **Condition 3** (directories `generated`, `v2`, or `models`) may still apply but is secondary if **condition b** is true.  
- **Unresolved Alternative**: The mapping of **condition b** to **@example/core** is inferred from feedback, but other scenarios (e.g., paths in `sdk/tests/` without `v2`/`models`) require further validation.
</trajectory_skill>

<trajectory_skill id="H19">


The path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the specified conditions (a, b, c, d, e, or f). The directory structure does not include `payments`, `tests`, `generated`, `v2`, or `models`, and the filename does not end with `.py`. Since none of the conditions apply, the default label `@example/core` is used. However, the user's submission of `@example/core` was marked incorrect, indicating the correct team must be one of the remaining options. 

The path resides in `sdk/src/`, which is not explicitly tied to any of the other conditions, but the absence of `payments`, `tests`, or versioned directories (`v1`, `v2`) suggests it does not belong to the `@example/payments` or `@example/quality` teams. The filename `.ts` does not trigger any condition, leaving `@example/sdk-tooling` as the most plausible alternative. 

**Skill Induction**:  
The observations establish that paths in `sdk/src/` without `payments`, `tests`, `generated`, `v2`, or `models` directories, and without `.py` filenames, default to `@example/core`. However, the feedback rules out this default, implying alternative team mappings may exist. The correct team for such paths is likely `@example/sdk-tooling`, though this remains untested. 

**Instance-Specific Guidance**:  
For paths in `sdk/src/` without `payments`, `tests`, `generated`, `v2`, or `models`, the team is not definitively `@example/core` (as feedback rules it out). Further analysis of directory structure and file type may be needed to determine the correct team.
</trajectory_skill>