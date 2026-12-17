<trajectory_skill id="H01">


The observation shows that when a file path matches condition **a** (i.e., starts with `sdk/src/payments/` or `sdk/tests/payments/`), the correct team is **@example/payments**, not **@example/sdk-tooling**. This rules out the possibility that such paths belong to **@example/sdk-tooling**. However, the presence of other directory components like `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) does not override condition **a** due to its higher priority. 

**Skill:**  
If a path satisfies **a** (payments directory directly after `sdk/src/` or `sdk/tests/`), the team is **@example/payments**. This observation invalidates **@example/sdk-tooling** for such paths. Untested: Whether **@example/quality** or **@example/core** could overlap with **a** in other cases.  

**Guidance:**  
Prioritize **a** over other conditions. Paths under `sdk/src/payments/` or `sdk/tests/payments/` are owned by **@example/payments**, even if they include `generated`, `v2`, or `models` subdirectories.
</trajectory_skill>

<trajectory_skill id="H02">


The observation indicates that when a file path includes a directory named `generated`, the correct team is `@example/sdk-tooling`. This rules out `@example/payments` as the owner for the given path. The presence of `generated` in the directory structure (condition c) directly maps to the `sdk-tooling` team, as such directories often house auto-generated code. While other possibilities (e.g., `@example/core` or `@example/quality`) remain untested, the evidence here definitively excludes `@example/payments`. 

**Skill**: If a file path contains a directory named `generated`, the team is `@example/sdk-tooling`. This is supported by the observation where the path `sdk/src/orders/v2/generated/...` was incorrectly labeled as `@example/payments`. 

**Unresolved Alternative**: The absence of `v2` or `models` in the path (conditions d/e) and the `.py` filename (condition f) could suggest other teams, but these remain untested in this context.
</trajectory_skill>

<trajectory_skill id="H03">


The path `sdk/src/orders/v2/generated/models/dispatch.py` contains the directory `generated`, which satisfies condition **c**. Since this is the first true condition in order, the team is mapped to **@example/sdk-tooling**. The submitted label `@example/quality` was incorrect.

**Skill Induction**:  
Observations establish that paths with a `generated` directory (condition **c**) are assigned to `@example/sdk-tooling`. This aligns with the pattern that generated code often falls under tooling teams. However, alternative mappings (e.g., `generated` mapping to another team) remain possible without contradicting the evidence. Trajectory ID H03 rules out `@example/quality` for this path, confirming the correct label as `@example/sdk-tooling`.  

**Guidance**: Prioritize `generated` directories for `@example/sdk-tooling`. Unresolved: Could `generated` also map to `@example/core` in other contexts?
</trajectory_skill>

<trajectory_skill id="H04">


The observation establishes that paths starting with `sdk/tests/` (condition **b**) do not map to the default label `@example/core`. This rules out the default label for this condition, suggesting that **condition b** corresponds to a different team (e.g., `@example/quality`). However, without additional examples, this mapping remains untested. The example path's incorrect submission of `@example/core` confirms that the correct label for this condition is not the default. 

**Skill**: Paths starting with `sdk/tests/` are associated with `@example/quality` (tested in this case), but other conditions (e.g., `generated`, `v2`, or `models`) may map to different teams. The default label `@example/core` is only valid if none of the three conditions are met. 

**Unresolved Alternative**: Could `sdk/tests/` paths belong to another team (e.g., `@example/sdk-tooling`)? Further examples are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H05">


The observation establishes that when none of the conditions a (payments directory), b (tests), or e (models directory) are met, the default team is `@example/payments`. This is inferred from the example where the path did not satisfy any of these conditions but was correctly labeled as `@example/payments`. 

**Skill**: If the path does not meet conditions a (payments directory), b (tests), or e (models directory), the default team is `@example/payments`. This rule is based on the provided example and may not account for other potential mappings. 

**Unresolved Alternative**: The example does not clarify whether the default team is always `@example/payments` or if other conditions might override it in different contexts. Further observations are needed to confirm this pattern.
</trajectory_skill>

<trajectory_skill id="H06">


The observation shows that the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the `@example/payments` team. However, the submitted label was `@example/quality`, which is incorrect. This confirms that **condition a takes precedence over condition b** (which would map to `@example/quality` for test files). 

**Skill Induction**:  
Paths starting with `sdk/tests/payments/` (condition a) are owned by `@example/payments`, overriding other conditions like `b` (test files) or `f` (filename suffix). This is supported by the feedback ruling out `@example/quality` for this path. While condition **b** (test files) might suggest `@example/quality`, the presence of `payments` in the directory hierarchy (condition a) explicitly determines ownership. Unresolved: Could a deeper directory (e.g., `v2/generated`) override this? The current evidence rules out such alternatives.  

**Guidance**: Prioritize condition **a** for paths with `sdk/tests/payments/` regardless of filename or deeper directories.
</trajectory_skill>

<trajectory_skill id="H07">


The observation establishes that when a file path starts with `sdk/tests/` (condition b), the team is `@example/core`. This overrides other conditions like the presence of `generated` directories (condition c) due to the ordered evaluation. The example confirms that condition b directly maps to `@example/core`, even when other conditions (e.g., c) are also true. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/core`. This is supported by the example where `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/core`. However, this does not rule out alternative mappings for other paths, and further observations are needed to confirm consistency. 

**Unresolved Alternative:**  
It is possible that condition b might map to a different team in other contexts, but the current example confirms `@example/core` as the correct label for paths starting with `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H08">


The observation establishes that when a file path starts with `sdk/tests/` (condition b), the team is `@example/core`. This aligns with the example's correct label. However, this rule is provisional and does not rule out other scenarios where condition b might map to different labels in other contexts. The example confirms the mapping for this specific case but does not generalize to all instances of condition b. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/core`. This is supported by the observation (ID H08), but untested for other cases. Alternative mappings for condition b remain possible without additional data.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that paths under `sdk/tests/payments/` (condition a) are assigned to `@example/payments`. This aligns with the correct label in the example. However, condition b (paths starting with `sdk/tests/`) could also apply, but condition a takes precedence due to its earlier evaluation order. The example does not test interactions between conditions beyond this scenario. Unresolved: If a path satisfies both a and b, the order of conditions ensures a overrides b, but no evidence exists for other overlapping cases. 

**Instance-specific guidance**: Prioritize condition a for paths in `sdk/tests/payments/`. For paths in `sdk/tests/` but not under `payments/`, evaluate other conditions (e.g., `generated`, `v2`, or `models` directories) next. 

**Unresolved alternative**: Could a path in `sdk/tests/payments/` with a `.py` file (fact f) trigger a different team? The example does not address this, so it remains untested.
</trajectory_skill>

<trajectory_skill id="H10">


The path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`). This directly maps to the team `@example/payments`. However, the submitted label `@example/sdk-tooling` was incorrect. The feedback rules out this label, confirming that `@example/payments` is the correct team for this path. 

**Skill Induction**:  
When a path starts with `sdk/tests/payments/` (condition a), the owning team is always `@example/payments`. This overrides other conditions like `c`, `d`, or `e` (e.g., `v2` or `generated` directories) unless explicitly prioritized. The example demonstrates that condition a takes precedence, establishing a clear rule for paths rooted in `sdk/tests/payments/`.  

**Unresolved Alternative**:  
If a path includes `v2` or `generated` directories (conditions c/d/e) *and* matches condition a, the priority of condition a remains untested. However, the current trajectory confirms condition a’s validity for `payments`-specific paths.
</trajectory_skill>

<trajectory_skill id="H11">


The observations establish that the path "sdk/tests/payments/v1/custom/codecs/test_refund_codec.py" satisfies **condition a** (directory after `sdk/tests/` is `payments`), which would map to `@example/payments`. However, the feedback indicates this label is incorrect. This rules out `@example/payments` as the correct team. 

The path also satisfies **condition b** (starts with `sdk/tests/`), which would map to `@example/quality`. Since condition a is evaluated first, this suggests the rules may prioritize condition a over condition b, but the incorrect feedback implies the actual mapping might differ. 

The team `@example/sdk-tooling` is a possible alternative, as the path contains `v1` (a version directory), which might fall under tooling. However, this is untested. The default `@example/core` remains a fallback if all conditions fail, but the path clearly meets condition a. 

**Skill:**  
For paths starting with `sdk/tests/payments/`, the team is typically `@example/payments`, but incorrect feedback suggests this may not always hold. The presence of versioned directories like `v1` might indicate `@example/sdk-tooling`, though this requires further validation. Prioritize condition a unless feedback contradicts it.  

**Unresolved Alternative:**  
The mapping between conditions and teams is ambiguous. The correct team for condition a may not be `@example/payments`, but this requires additional data to confirm.
</trajectory_skill>

<trajectory_skill id="H12">


The observations establish that the presence of the directory component `v2` (condition d) triggers the team `@example/payments`. This contradicts the initial assumption that `v2` would map to `@example/sdk-tooling`, but the example's correct label confirms that `v2` is associated with `@example/payments`. This suggests an untested possibility that `v2` directories are part of the payments module, even if they are not directly nested under `payments`. The evidence rules out the mapping of `v2` to `@example/sdk-tooling` in this context. 

**Skill for Future Cases:**  
If a path contains `v2` as a directory component (regardless of its position), assign it to `@example/payments`. This aligns with the example's correct label but requires further validation with additional observations.  

**Instance-Specific Guidance:**  
- Prioritize condition d (`v2`) over other conditions when determining the team.  
- Unresolved: Whether `v2` directories are exclusively tied to payments or if other modules (e.g., `models`, `generated`) might also map to payments in different contexts.  

**Example Trajectory ID:** H12
</trajectory_skill>

<trajectory_skill id="H13">


The observation establishes that when a file's path matches condition **a** (i.e., starts with `sdk/src/payments/` or `sdk/tests/payments/`), the correct team is **@example/payments**. This is confirmed by the example path `sdk/src/payments/v1/custom/models/refund.ts`, which satisfies condition **a**, yet the submitted label **@example/sdk-tooling** was marked incorrect. The feedback rules out **@example/sdk-tooling** for this case, but does not confirm other possibilities. 

**Skill:**  
If a file's path starts with `sdk/src/payments/` (condition **a**), the team is **@example/payments**. This is supported by the example where the path meets condition **a**, and the correct label is **@example/payments**. Other labels like **@example/sdk-tooling** are invalid for this case.  

**Unresolved Alternative:**  
While condition **e** (directory component `models`) is also true in this path, it is irrelevant because condition **a** takes precedence. Future cases may involve overlapping conditions, but this example confirms that **a** overrides other factors.
</trajectory_skill>

<trajectory_skill id="H14">


The observations indicate that the presence of a directory named `v2` (condition d) in the path leads to the team `@example/quality`, even when other conditions like `a` (payments directory) are also met. This suggests that the evaluation order prioritizes conditions related to `c`, `d`, and `e` over `a` and `b`. 

**Skill:**  
When evaluating a file path, check if any directory component is `generated`, `v2`, or `models` (conditions c, d, or e). If true, assign to `@example/quality`. If not, check if the path starts with `sdk/tests/` (condition b) for `@example/sdk-tooling`. If neither, verify if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a) for `@example/payments`. If all fail, default to `@example/core` if the filename ends with `.py` (condition f).  

**Unresolved Alternative:**  
The example may imply that `v2` (condition d) takes precedence over `a`, but this could be context-specific. Other paths with `v2` might still follow different rules.
</trajectory_skill>

<trajectory_skill id="H15">


The example path `sdk/tests/orders/v1/generated/models/test_dispatch.py` meets the condition `(c OR e)` (directory components `generated` or `models`) and maps to `@example/core`. This aligns with the feedback that the correct label is `@example/core`. 

**Skill Induction**:  
Paths containing `generated` or `models` directories are assigned to `@example/core`. This is supported by the example where the presence of `generated` and `models` triggers the second condition. However, other conditions (e.g., `a`, `b`, or `d`) could override this rule. The evidence rules out the possibility that this pattern is always true, but it is valid in this case.  

**Guidance**:  
- Check for `generated` or `models` in the path first.  
- If present, assign to `@example/core`.  
- If not, evaluate other conditions (e.g., `a` for payments, `b` for tests, or `d` for `v2`).  
- Default to `@example/sdk-tooling` if none apply.  

**Unresolved Alternative**:  
The example does not clarify whether `generated` or `models` always map to `@example/core` or if other factors (e.g., filenames ending in `.py`) might also influence the outcome.
</trajectory_skill>

<trajectory_skill id="H16">


Based on the observation H16, the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the `@example/payments` team. 

**Skill Induction**:  
Observation H16 establishes that paths under `sdk/src/payments/` (immediately after `sdk/src/`) are assigned to `@example/payments`. However, this does not rule out alternative scenarios where other conditions (e.g., `generated`, `v2`, or `models` directories) might apply in different contexts. For example, a path like `sdk/src/payments/generated/file.py` would trigger condition **c** instead. The current evidence only confirms the rule for `payments` directories immediately following `sdk/src/`. 

**Guidance**:  
- Prioritize condition **a** for paths starting with `sdk/src/payments/`.  
- Check for `generated`, `v2`, or `models` directories if condition **a** is not met.  
- Unresolved: Paths with nested `payments` directories (e.g., `sdk/src/other/payments/file.py`) may require further analysis.
</trajectory_skill>

<trajectory_skill id="H17">


The example path "sdk/tests/payments/v2/generated/models/refund.test.ts" starts with `sdk/tests/`, triggering **condition b**. This aligns with the **@example/quality** team, as test files in `sdk/tests/` are typically owned by the quality team. The submitted label **@example/core** was incorrect, confirming that condition b overrides other potential conditions (like c/d/e). 

**Skill:**  
Paths starting with `sdk/tests/` (condition b) are assigned to **@example/quality**, regardless of other directories or file extensions. This rules out the possibility of using c/d/e or f for this path. The presence of `generated`, `v2`, or `models` directories does not override condition b in this context. 

**Unresolved Alternative:**  
If a path starts with `sdk/tests/` but contains `generated`/`v2`/`models`, could it still belong to a different team? The feedback here confirms that condition b takes precedence, but further examples would be needed to confirm if this is a general rule.
</trajectory_skill>

<trajectory_skill id="H18">


The observations establish that paths containing any directory named `generated`, `v2`, or `models` are assigned to `@example/core`. This is confirmed by the example path `sdk/src/orders/v2/generated/models/dispatch.ts`, which satisfies the condition through the presence of `v2`, `generated`, and `models` directories. 

**Skill**: If a file path includes a directory named `generated`, `v2`, or `models`, it is owned by `@example/core`. Otherwise, check if the path starts with `sdk/tests/` (quality), then if it is under `sdk/src/payments/` (payments), and default to `@example/sdk-tooling`. 

**Unresolved Alternative**: The example does not involve `.py` files (fact `f`), so the default condition (`f`) remains untested. Future cases with `.py` files may require further validation. 

**Instance Guidance**: Prioritize checking for `generated`, `v2`, or `models` directories first. These are strong indicators for the `core` team.
</trajectory_skill>

<trajectory_skill id="H19">


The trajectory establishes that when a path satisfies condition a (directory after `sdk/src/` or `sdk/tests/` is `payments`), the team is `@example/core`. This contradicts the initial assumption that condition a maps to `@example/payments`, indicating an untested possibility that condition a might be associated with `@example/core` in this context. The example rules out other labels for this path, confirming `@example/core` as the correct label. 

**Skill:**  
If the path's directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/core`. This is supported by the observation where the path `sdk/tests/payments/v1/generated/...` was correctly labeled as `@example/core`. Alternative mappings (e.g., condition a → `@example/payments`) are untested and should be considered unresolved.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that when a directory component is exactly `models` (condition e), the team is `@example/core`. The submitted label `@example/sdk-tooling` was incorrect, confirming that `models` in the path maps to `@example/core`. 

**Skill**: If any directory component is `models`, the team is `@example/core`. This is supported by the example where `models` in `sdk/src/orders/v1/custom/models/dispatch.py` correctly maps to `@example/core`. 

**Unresolved Alternative**: Could `models` in subdirectories (e.g., `generated/models`) override this rule? The current example does not cover such cases, so it remains untested. 

**Guidance**: Prioritize `models` directories for `@example/core`. Check for `generated` or `v2` if ambiguity persists, but these are secondary to `models`.
</trajectory_skill>