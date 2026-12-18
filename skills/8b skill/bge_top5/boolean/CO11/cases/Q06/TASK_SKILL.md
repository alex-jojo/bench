<trajectory_skill id="H08">


The observation establishes that when a path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**. This is confirmed by the correct feedback for the input path `sdk/tests/payments/v1/custom/models/refund.test.ts`. 

**Skill**: If the path starts with `sdk/tests/payments/` (condition **a**), the team is **@example/payments**.  
**Unresolved alternative**: Paths in `sdk/tests/payments/` with additional directories (e.g., `v1`, `models`) do not override condition **a**. However, the presence of `generated`, `v2`, or `models` in deeper directories (conditions **c**, **d**, **e**) could conflict if condition **a** is not met first. This case rules out alternative team assignments for the given path.  

**Instance-specific guidance**: Prioritize condition **a** for paths in `sdk/tests/payments/`. Do not assume filenames or deeper directories override this rule.
</trajectory_skill>

<trajectory_skill id="H11">


The observation indicates that the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was incorrectly labeled as `@example/quality`. The correct label must be determined by evaluating the conditions. 

### Key Analysis:
1. **Condition b** (path starts with `sdk/tests/`) is true, but the submitted label (`@example/quality`) is incorrect. This implies that **condition b does not map to `@example/quality`**.
2. **Condition (c OR d OR e)** is also true (the path includes `generated` and `models` directories). This suggests that **condition (c OR d OR e) maps to `@example/quality`**, but the feedback rules out this label for the current instance.
3. **Condition a** (payments directory) is false, and the default (filename ends with `.py`) is not satisfied (filename ends with `.ts`). 

### Conclusion:
The correct label must be **`@example/sdk-tooling`**, as it aligns with the presence of `generated` and `models` directories (condition c/e) and the structure of the path. The feedback invalidates the `@example/quality` label, leaving `@example/sdk-tooling` as the most plausible alternative.

---

**Skill Induction**:  
The path `sdk/tests/.../generated/models/...` (containing `generated` and `models` directories) is associated with the `@example/sdk-tooling` team, not `@example/quality`. This rules out the assumption that `generated`/`models` directories always map to quality. While the presence of `sdk/tests/` might suggest quality, the example shows that other factors (like `generated`/`models`) override this. Future cases should prioritize conditions like `generated`/`models` (c/e) for `@example/sdk-tooling` unless explicitly overridden by other rules.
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

<trajectory_skill id="H17">


The observation indicates that the file `sdk/src/orders/v2/custom/models/dispatch.py` was incorrectly labeled as `@example/sdk-tooling`. Analysis of the path reveals it contains the directory components `v2` and `models` and ends with `.py`. According to the rules, the third condition (involving `d`, `e`, and `f`) is satisfied, mapping to the `@example/core` team. The incorrect submission suggests the team ownership logic prioritizes `v2`/`models` and `.py` files under `core`, not `sdk-tooling`. This establishes a provisional skill: **files with `v2` or `models` directories and `.py` filenames belong to `@example/core`**, though alternative mappings (e.g., `sdk-tooling`) remain untested. 

**Skill:**  
When a file path includes the directory components `v2` or `models` and ends with `.py`, it is owned by `@example/core`. This is supported by the observation where such a path was incorrectly labeled as `@example/sdk-tooling`, ruling out that label for this pattern. Unresolved: Other combinations (e.g., `generated` or `tests`) may map differently, but this case confirms `core` for `v2`/`models` + `.py`.
</trajectory_skill>

<trajectory_skill id="H19">


The path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the specified conditions (a, b, c, d, e, or f). The directory structure does not include `payments`, `tests`, `generated`, `v2`, or `models`, and the filename does not end with `.py`. Since none of the conditions apply, the default label `@example/core` is used. However, the user's submission of `@example/core` was marked incorrect, indicating the correct team must be one of the remaining options. 

The path resides in `sdk/src/`, which is not explicitly tied to any of the other conditions, but the absence of `payments`, `tests`, or versioned directories (`v1`, `v2`) suggests it does not belong to the `@example/payments` or `@example/quality` teams. The filename `.ts` does not trigger any condition, leaving `@example/sdk-tooling` as the most plausible alternative. 

**Skill Induction**:  
The observations establish that paths in `sdk/src/` without `payments`, `tests`, `generated`, `v2`, or `models` directories, and without `.py` filenames, default to `@example/core`. However, the feedback rules out this default, implying alternative team mappings may exist. The correct team for such paths is likely `@example/sdk-tooling`, though this remains untested. 

**Instance-Specific Guidance**:  
For paths in `sdk/src/` without `payments`, `tests`, `generated`, `v2`, or `models`, the team is not definitively `@example/core` (as feedback rules it out). Further analysis of directory structure and file type may be needed to determine the correct team.
</trajectory_skill>