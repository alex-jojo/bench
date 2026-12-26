---
name: path-to-team-mapping-logic
description: |
  Hierarchical file path evaluation for team assignment based on prioritized conditions
---

### Hierarchical File Path Evaluation for Team Assignment  

**Purpose**  
Define the ordered logic for determining team ownership based on file path components and prioritized conditions.  

**When to Use**  
When evaluating a file path to assign it to a team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`).  

**Inputs / Expected Context**  
- A file path string  
- Knowledge of directory components (`generated`, `v2`, `models`) and file extensions (`.py`)  

**Workflow**  
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. This overrides all other conditions.  
2. **Check Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.  
3. **Check Conditions c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (at any depth), or if the file ends with `.py`, assign `@example/sdk-tooling`.  
4. **Default**: If none of the above conditions apply, assign `@example/core`.  

**Verification**  
- Confirm that the first matching condition in the priority order (`a` > `b` > `c/d/e/f`) determines the team label.  
- Validate that deeper directory components or file extensions do not override higher-priority conditions.  

**Constraints / Guardrails**  
- Conditions must be evaluated in strict order (`a` > `b` > `c/d/e/f`).  
- No condition may override a higher-priority condition unless explicitly defined.  
- The default (`@example/core`) applies only when no conditions match.  

**Output**  
A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the prioritized evaluation of the file path.
