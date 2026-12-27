<trajectory_skill id="H03">


The correct team for the file path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is determined by the following logic:

1. **Condition b** is satisfied because the path starts with `sdk/tests/`. This directly maps to the label `@example/quality` per the rules.  
2. **Condition a** (payments module) and **conditions c/d/e** (directories like `generated`, `v2`, or `models`) are not checked because condition b is true and takes precedence.  
3. The filename ends with `.ts`, but this does not affect the team assignment since the rules prioritize directory structure over filename extensions.

**Skill Induction**:  
If a file path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the example where `sdk/tests/...` explicitly satisfies condition b. Other conditions (e.g., `generated`, `v2`, or `models` directories) are irrelevant here due to the priority of condition b.  

**Instance-Specific Guidance**:  
- Always check condition b first.  
- If `sdk/tests/` is present, the team is `@example/quality` regardless of deeper directories or filenames.  
- Unresolved alternatives: If the path starts with `sdk/src/payments/`, condition a would apply, but this case is not tested here.  

**Skill**:  
If the path starts with `sdk/tests/`, the team is `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H04">


The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). The conditions are evaluated in order: **a** (false), **b** (false), then **c** (true). 

**Skill Induction**:  
The path includes the `generated` directory, which triggers condition **c**, mapping to the team `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, indicating that the correct team is determined by the presence of `generated` (condition c). 

**Unresolved Alternatives**:  
- If `generated` were not present, the default team (`@example/core`) would apply.  
- The presence of `v2` (condition d) or `models` (condition e) does not override condition c, as the first true condition takes precedence.  

**Instance-Specific Guidance**:  
- **Condition c** (`generated`) always maps to `@example/sdk-tooling`.  
- **Condition a** (`payments` directory) or **condition b** (`sdk/tests/`) would override this if true.  

**Final Answer**:  
`@example/sdk-tooling`
</trajectory_skill>

<trajectory_skill id="H06">


The correct team for the file path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` is determined by the presence of the `generated` directory component (condition c). Despite the path starting with `sdk/tests` (condition b), the `generated` directory in the path satisfies condition c, which maps to the team `@example/sdk-tooling`. 

**Skill Induction:**  
The presence of the `generated` directory (condition c) overrides other conditions (a and b) when evaluating team ownership. This indicates that files in directories containing `generated` are assigned to `@example/sdk-tooling`, even if they are in `sdk/tests/`. 

**Unresolved Alternatives:**  
The order of condition evaluation (a → b → c) may not always align with the example, suggesting that condition c could be prioritized in certain contexts. However, the example explicitly confirms that `generated` directories lead to `@example/sdk-tooling`, even when other conditions are met. 

**Instance-Specific Guidance:**  
- If a file path contains `generated` in any directory, it is assigned to `@example/sdk-tooling`.  
- The `generated` directory takes precedence over `sdk/tests/` in this context.  
- The default team (`@example/core`) applies only when none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H08">


The file path `sdk/tests/orders/v1/generated/models/test_dispatch.py` satisfies **condition b** (starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/sdk-tooling` is incorrect because condition b takes precedence over other conditions. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If no condition applies, the default is `@example/core`. Conditions like `generated` or `v2` only override if earlier conditions (like `sdk/tests/`) are false.  

**Unresolved Alternative:**  
A file in `sdk/tests/` could also fall under `@example/sdk-tooling` if it contains generated code, but the presence of `sdk/tests/` in the path prioritizes `@example/quality`.  

**Instance Guidance:**  
Check if the path starts with `sdk/tests/` first. If yes, assign `@example/quality`. Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H18">


The file path `sdk/src/orders/v2/custom/models/dispatch.ts` is evaluated as follows:

1. **Condition a** (payments directory after `sdk/src/`): Fails (`orders` ≠ `payments`).  
2. **Condition b** (starts with `sdk/tests/`): Fails (`sdk/src/`).  
3. **Condition c** (contains `generated`): Fails (no `generated` in path).  
4. **Condition d** (contains `v2`): **True** (`v2` is a directory component).  

Since **condition d** is true, the team is determined by this rule. The `v2` directory is part of the core team's scope, as it is a versioned module likely tied to foundational infrastructure. The submitted label `@example/quality` was incorrect, confirming the correct team is `@example/core`.

**Skill:**  
If a file path contains a directory named `v2`, assign it to `@example/core`. This is validated by the presence of `v2` in the path, which aligns with core team responsibilities. Unresolved alternatives include `@example/sdk-tooling`, but the `v2` prefix strongly favors `@example/core`.  

**Answer:** `@example/core`
</trajectory_skill>