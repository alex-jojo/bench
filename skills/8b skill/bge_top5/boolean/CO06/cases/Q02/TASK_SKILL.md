<trajectory_skill id="H03">


The path `sdk/src/orders/v2/generated/models/dispatch.py` contains the directory `generated`, which satisfies condition **c**. Since this is the first true condition in order, the team is mapped to **@example/sdk-tooling**. The submitted label `@example/quality` was incorrect.

**Skill Induction**:  
Observations establish that paths with a `generated` directory (condition **c**) are assigned to `@example/sdk-tooling`. This aligns with the pattern that generated code often falls under tooling teams. However, alternative mappings (e.g., `generated` mapping to another team) remain possible without contradicting the evidence. Trajectory ID H03 rules out `@example/quality` for this path, confirming the correct label as `@example/sdk-tooling`.  

**Guidance**: Prioritize `generated` directories for `@example/sdk-tooling`. Unresolved: Could `generated` also map to `@example/core` in other contexts?
</trajectory_skill>

<trajectory_skill id="H07">


The observation establishes that when a file path starts with `sdk/tests/` (condition b), the team is `@example/core`. This overrides other conditions like the presence of `generated` directories (condition c) due to the ordered evaluation. The example confirms that condition b directly maps to `@example/core`, even when other conditions (e.g., c) are also true. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/core`. This is supported by the example where `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/core`. However, this does not rule out alternative mappings for other paths, and further observations are needed to confirm consistency. 

**Unresolved Alternative:**  
It is possible that condition b might map to a different team in other contexts, but the current example confirms `@example/core` as the correct label for paths starting with `sdk/tests/`.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that paths under `sdk/tests/payments/` (condition a) are assigned to `@example/payments`. This aligns with the correct label in the example. However, condition b (paths starting with `sdk/tests/`) could also apply, but condition a takes precedence due to its earlier evaluation order. The example does not test interactions between conditions beyond this scenario. Unresolved: If a path satisfies both a and b, the order of conditions ensures a overrides b, but no evidence exists for other overlapping cases. 

**Instance-specific guidance**: Prioritize condition a for paths in `sdk/tests/payments/`. For paths in `sdk/tests/` but not under `payments/`, evaluate other conditions (e.g., `generated`, `v2`, or `models` directories) next. 

**Unresolved alternative**: Could a path in `sdk/tests/payments/` with a `.py` file (fact f) trigger a different team? The example does not address this, so it remains untested.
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

<trajectory_skill id="H17">


The example path "sdk/tests/payments/v2/generated/models/refund.test.ts" starts with `sdk/tests/`, triggering **condition b**. This aligns with the **@example/quality** team, as test files in `sdk/tests/` are typically owned by the quality team. The submitted label **@example/core** was incorrect, confirming that condition b overrides other potential conditions (like c/d/e). 

**Skill:**  
Paths starting with `sdk/tests/` (condition b) are assigned to **@example/quality**, regardless of other directories or file extensions. This rules out the possibility of using c/d/e or f for this path. The presence of `generated`, `v2`, or `models` directories does not override condition b in this context. 

**Unresolved Alternative:**  
If a path starts with `sdk/tests/` but contains `generated`/`v2`/`models`, could it still belong to a different team? The feedback here confirms that condition b takes precedence, but further examples would be needed to confirm if this is a general rule.
</trajectory_skill>