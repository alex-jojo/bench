---
name: CO-co05-h13
description: |
  **Skill Induction for Instance H13**
---

**Skill Induction for Instance H13**  
**Observation:** The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/` (fact **b** is true) and contains directories `generated` (fact **c**), `v2` (fact **d**), and `models` (fact **e**). The filename ends in `.ts`, so fact **f** is false.  

**Inferred Rule:**  
If **b** is true **and** (**c** OR **d** OR **e**) is true, the correct label is **@example/sdk-tooling** (not **@example/core** as submitted).  

**Evidence:**  
- The submission of **@example/core** was marked incorrect for this path.  
- The presence of `generated`, `v2`, and `models` in a test directory strongly correlates with SDK tooling infrastructure (e.g., generated test code for API models).  

**Unresolved Alternatives:**  
- Could **@example/quality** be valid? Unlikely, as quality teams typically handle validation logic, not generated test scaffolding.  
- Could **@example/payments** be valid? No, as the path does not contain `payments` (fact **a** is false).  

**Instance-Specific Guidance:**  
For paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models`, prioritize **@example/sdk-tooling**. Avoid **@example/core** unless the file is a core SDK implementation (not tests or generated code).
