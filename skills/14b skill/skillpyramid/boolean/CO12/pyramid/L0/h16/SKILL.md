---
name: CO-co12-h16
description: |
  **Skill Induction for Instance H16**
---

**Skill Induction for Instance H16**

**Observation:**  
Path: `sdk/src/payments/v1/custom/models/refund.ts`  
Submitted label: `@example/sdk-tooling` (incorrect)  
Correct label: `@example/payments`  

**Key Inference:**  
- **Condition a** is satisfied: The path starts with `sdk/src/payments/`, making the module explicitly **payments**.  
- **Condition b** (starts with `sdk/tests/`) is false.  
- **Condition 3** (any occurrence of `generated`, `v2`, or `models`) is irrelevant here because **condition a** is evaluated first and takes precedence.  

**Rule Established:**  
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of later directory components (e.g., `models`, `v1`) or file type (e.g., `.ts`).  

**Unresolved Alternative:**  
The presence of `models` might suggest a different team, but the priority of condition a overrides this. No evidence rules out `@example/payments` as the correct label here.  

**Future Guidance:**  
Always prioritize **condition a** (immediate `payments` directory under `sdk/src` or `sdk/tests`). Ignore later components like `models` or `v1` unless condition a is false.
