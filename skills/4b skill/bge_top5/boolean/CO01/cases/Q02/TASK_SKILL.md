<trajectory_skill id="H04">


The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). This matches the third condition in the ordered evaluation, making it the first true condition. The correct team is **@example/sdk-tooling**, as generated files are typically part of SDK tooling. 

**Skill Induction**:  
The path includes the `generated` directory, which triggers the third condition, assigning the team to `@example/sdk-tooling`. The filename ending in `.ts` (not `.py`) and the presence of `v2`/`models` do not override this. The default (e.g., `@example/core`) is only used if none of the conditions apply.  

**Unresolved Alternative**:  
If the path had no `generated`, `v2`, or `models` directories, the default would apply, but this case is resolved by condition c.  

**Instance-Specific Guidance**:  
Always check for `generated` directories first. If present, assign to `@example/sdk-tooling`.
</trajectory_skill>

<trajectory_skill id="H05">


The correct team for the file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` is determined by evaluating the conditions in order. 

**Analysis:**
- **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. The path starts with `sdk/tests/`, but the next directory is `orders`, not `payments`. **Condition a is false**.
- **Condition b**: The path starts with `sdk/tests/`. This is **true**. According to the rules, this maps to the team `@example/core`.
- **Condition c**: A directory component is `generated`. The path does not contain `generated`. **Condition c is false**.

Since **condition b is true**, the team is `@example/core`. The example confirms this as the correct label.

**Skill Induction:**
- **Observed Pattern**: When the path starts with `sdk/tests/`, the team is `@example/core`.
- **Unresolved Alternative**: If the path contains `models` (e.g., `models/`), it could also map to `@example/core`, but this is not explicitly covered by the conditions. Further examples are needed to confirm if `models` is a separate condition or part of the default.

**Instance-Specific Guidance:**
- **Condition b** (`sdk/tests/`) directly maps to `@example/core` in this case.
- **Condition e** (`models`) is not part of the three conditions but may still influence the team in some contexts. However, the example confirms that `@example/core` is the correct label when condition b is met. 

**Final Answer:** `@example/core` is the correct team for this file path.
</trajectory_skill>

<trajectory_skill id="H11">


The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.ts` is determined by evaluating the conditions in order. The path includes the directory component `v2`, which satisfies condition **d** (a directory component is exactly `v2`). Since this is the first true condition, the team associated with `v2` is selected. Based on the allowed labels and the mapping of conditions to teams, the correct label is `@example/core`.

**Skill:**  
The presence of the `v2` directory component in the path maps to the `@example/core` team. If the path includes `v2`, the team is `@example/core`. If `v2` is absent but `models` is present, the team is `@example/payments`. If neither `v2` nor `models` is present, the team defaults to `@example/sdk-tooling` or `@example/quality` based on other conditions.  

**Instance-specific guidance:**  
In this case, the `v2` directory component directly triggers the `@example/core` team. The initial submission of `@example/sdk-tooling` was incorrect because it did not align with the `v2` condition.
</trajectory_skill>

<trajectory_skill id="H13">


The file path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` satisfies **condition b** (path starts with `sdk/tests/`) and **conditions c and e** (directories `generated` and `models` are present). However, the feedback indicates that `@example/quality` was incorrect. This implies that the correct team is determined by **condition c or e**, which are evaluated **before condition b** in the prioritized conditions. 

**Skill:**  
If a file path starts with `sdk/tests/` **and** contains `generated` or `models` directories, the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`.  

**Unresolved Alternative:**  
The conditions may be ordered differently (e.g., `generated/models` takes precedence over `sdk/tests/`), but the feedback suggests that `@example/sdk-tooling` is correct in this case.  

**Instance-Specific Guidance:**  
Check for `generated` or `models` directories **before** evaluating `sdk/tests/` as the primary condition.
</trajectory_skill>

<trajectory_skill id="H16">


The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not satisfy any of the specific conditions (a-f) outlined in the task. None of the directory components match "payments", "generated", "v2", or "models", and the filename does not end with `.py`. Since no conditions are met, the default label `@example/core` is applied. The submission was correct, confirming that this file belongs to the `@example/core` team. 

**Skill:**  
The default label `@example/core` is used when none of the conditions (a-f) are satisfied. No evidence rules out other teams in this case, leaving `@example/core` as the confirmed ownership. Alternative explanations (e.g., indirect matches in deeper directories) are not supported by the path structure.
</trajectory_skill>