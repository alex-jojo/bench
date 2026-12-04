---
name: CO-co04-h18
description: |
  Skill Induction for File Ownership Assignment
---

### Skill Induction for File Ownership Assignment

**Observation**:  
The path `sdk/src/orders/v2/custom/models/dispatch.ts` triggered condition **d** (directory `v2`) and **e** (directory `models`), both of which are part of the third condition (`c OR d OR e OR f`). This condition maps to **@example/sdk-tooling**, not **@example/quality** (submitted).  

**Evidence**:  
- Condition **a** (directory `payments` after `sdk/src/`) is false (directory is `orders`).  
- Condition **b** (path starts with `sdk/tests/`) is false (path starts with `sdk/src/`).  
- Condition **d** and **e** are true (directories `v2` and `models` exist).  

**Unresolved Alternatives**:  
- The mapping of conditions to labels (e.g., `c OR d OR e OR f` → `@example/sdk-tooling`) is inferred but not explicitly stated in the task rules.  
- No direct rule links `v2` or `models` to `@example/sdk-tooling` in the problem description.  

**Guidance for Future Cases**:  
If a path contains `v2` or `models` as directory components (regardless of depth), assign **@example/sdk-tooling** unless a higher-priority condition (like **a** or **b**) is met. Avoid assuming `@example/quality` for paths with `v2`/`models` unless explicitly stated.  

**Example**:  
For `sdk/src/payments/...`, use **@example/payments** (condition **a**). For `sdk/tests/...`, use **@example/quality** (condition **b**). For paths with `v2`/`models`, use **@example/sdk-tooling** (condition **c OR d OR e OR f**). Default to **@example/core** otherwise.  

**Unresolved**:  
The exact label mappings for conditions **a**, **b**, and **c OR d OR e OR f** are not explicitly defined in the task rules, requiring inference from feedback.
