---
name: CO-co08-h12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a file path starts with `sdk/tests/` and contains `generated` or `models` directories, assign to `@example/sdk-tooling`.  

**Observations from H12:**  
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
- Matches:  
  - `sdk/tests/` (Condition b: true)  
  - `generated` (Condition c: true)  
  - `models` (Condition e: true)  

**Reasoning:**  
The submission of `@example/quality` was incorrect. The presence of `generated` and `models` directories (SDK code generation infrastructure) suggests the file is part of **tooling** for SDK development, not quality assurance. Files in `sdk/tests/` with these directories likely belong to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `sdk/tests/` paths with `payments` directories belong to `@example/payments`? Possibly, but `generated/models` implies tooling, not business logic.  
- `@example/core` is a fallback but less likely here.  

**Supporting Trajectory:** H12.
