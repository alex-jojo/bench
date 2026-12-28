---
name: CO-co04-h04
description: |
  The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). The conditions are evaluated in order: **a** (false), **b** (false), then **c** (true).
---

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
