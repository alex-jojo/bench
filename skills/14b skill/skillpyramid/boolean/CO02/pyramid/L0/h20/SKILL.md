---
name: CO-co02-h20
description: |
  **Provisional Skill for Instance H20**
---

**Provisional Skill for Instance H20**  
If the path starts with `sdk/tests/payments/` and contains the `generated` or `models` directories, the team is **@example/payments** (not @example/sdk-tooling).  

**Observations from H20**:  
- The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies **a** (directory after `sdk/tests/` is `payments`) and **b** (starts with `sdk/tests/`).  
- It also includes **c** (`generated`) and **e** (`models`).  
- The incorrect submission of `@example/sdk-tooling` suggests that **a** (and possibly **b**) maps to **@example/payments**, not tooling.  

**Unresolved Alternatives**:  
- Could **c** (generated) and **e** (models) imply **@example/core** or **@example/quality**?  
- No evidence rules out **@example/quality** for test files, but **a** and **b** strongly align with **@example/payments**.  

**Instance-Specific Guidance**:  
Prioritize **a** (payments directory) and **b** (test files) for **@example/payments**. Avoid assuming **@example/sdk-tooling** for generated/test files in payments.
