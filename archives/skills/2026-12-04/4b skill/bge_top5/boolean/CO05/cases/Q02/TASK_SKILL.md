<trajectory_skill id="H02">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not satisfy any of the three conditions (a, b, or c/d/e) for team assignment. 

- **Condition a** fails because the directory after `sdk/src/` is `orders`, not `payments`.  
- **Condition b** fails because the path does not start with `sdk/tests/`.  
- **Conditions c/d/e** fail because none of the directories (`generated`, `v2`, or `models`) are present in the path.  
- **Condition f** (filename ends with `.py`) also fails since the filename ends with `.ts`.  

Since none of the conditions are met, the **default** is applied. The default maps to `@example/core` as the fallback team. The submitted label `@example/sdk-tooling` was incorrect, confirming that the correct team is `@example/core`.

**Skill**:  
If none of the conditions (a, b, c/d/e, or f) are met, the default team is `@example/core`. Unresolved alternatives include potential misinterpretations of directory hierarchies or filename extensions, but the rules explicitly prioritize conditions in order.  

**Instance-specific guidance**:  
- Always verify that `payments` directories are directly under `sdk/src/` or `sdk/tests/`.  
- Check for `generated`, `v2`, or `models` in any depth if conditions a/b fail.  
- Default to `@example/core` when all conditions are unmet.
</trajectory_skill>

<trajectory_skill id="H03">


The path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` starts with `sdk/tests/`, satisfying **condition b** (path starts with `sdk/tests/`). This triggers the team `@example/quality` as per the rules. However, the submitted label `@example/sdk-tooling` was incorrect, indicating the correct team is `@example/quality`.

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains `generated`, `v2`, or `models` in any directory, the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core`.  
**Unresolved Alternative:**  
The presence of `v2` in the path (condition d) could conflict with condition b, but conditions are evaluated in order, so `b` takes precedence. This leaves `@example/quality` as the correct label.
</trajectory_skill>

<trajectory_skill id="H09">


The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is `@example/payments`. This is determined by the presence of the `generated` directory (condition c) and `v2` directory (condition d), which both are part of the conditions that map to the `@example/payments` team. However, the initial conditions evaluation suggested that the path starts with `sdk/tests/` (condition b), which would typically map to `@example/quality`. The correct team being `@example/payments` indicates that the conditions must prioritize the presence of `generated` or `v2` directories over the `sdk/tests/` prefix. This suggests that the team assignment is influenced by deeper directory components rather than the immediate parent directory. 

**Skill:** The team is determined by the presence of specific directories (`generated`, `v2`, or `models`) in the path, which override the initial `sdk/tests/` prefix. If `generated` or `v2` are present, the team is `@example/payments`. If not, the team is determined by the `sdk/tests/` prefix. 

**Instance-specific guidance:** The example shows that `generated` and `v2` directories in the path override the `sdk/tests/` prefix, leading to the `@example/payments` team. This indicates that deeper directory components have higher priority in team assignment.
</trajectory_skill>

<trajectory_skill id="H15">


The correct team for the file path `sdk/tests/orders/v2/custom/models/dispatch.test.ts` is `@example/core`. 

**Skill Induction:**  
The path starts with `sdk/tests/` (condition b), and contains directories `v2` and `models` (conditions d and e). Based on the feedback, the correct team is `@example/core`, indicating that the presence of `v2` and `models` in the path does not trigger `@example/sdk-tooling` or `@example/quality`. The default team (`@example/core`) is applied when none of the specific conditions (a, b, c, d, e) are met, or when the conditions conflict with the feedback. 

**Unresolved Alternatives:**  
The mapping of conditions to teams is ambiguous, as the presence of `v2` and `models` in the path does not align with the expected team `@example/sdk-tooling` or `@example/quality`. This suggests that the conditions may prioritize the default team (`@example/core`) when the path starts with `sdk/tests/` and contains certain directories. 

**Instance-Specific Guidance:**  
If a file path starts with `sdk/tests/` and contains `v2` or `models`, the team is `@example/core`. This overrides the default behavior of `@example/quality` or `@example/sdk-tooling` in such cases.
</trajectory_skill>

<trajectory_skill id="H20">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` does not satisfy any of the specified conditions (a, b, c, d, e). 

- **Condition a**: The directory after `sdk/src/` is `orders`, not `payments`.  
- **Condition b**: The path does not start with `sdk/tests/`.  
- **Conditions c, d, e**: None of the directory components (`sdk`, `src`, `orders`, `v1`, `custom`, `codecs`) match `generated`, `v2`, or `models`.  

Since all conditions fail, the **default** label is applied. The allowed labels include `@example/core`, which is the correct team for this file.  

**Skill**:  
The default label (`@example/core`) is used when none of the specific conditions (a, b, c, d, e) are met. This applies to files not related to `payments`, `tests`, `generated`, `v2`, or `models` in the `sdk/src/` directory.  

**Unresolved Alternative**:  
If the file is part of a `models` directory deeper in the path (e.g., `sdk/src/models/...`), it would trigger condition e. However, this path does not contain such a directory.  

**Instance-Specific Guidance**:  
Check for `payments`, `tests`, `generated`, `v2`, or `models` in the path hierarchy. If none are present, default to `@example/core`.
</trajectory_skill>