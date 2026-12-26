---
name: CO-co04-h07
description: |
  **Skill:**
---

**Skill:**  
If a path contains any of `generated`, `v2`, or `models` at any depth, assign it to `@example/sdk-tooling` **before** evaluating other conditions. This overrides the `payments` module detection (`a`) because the presence of these directories indicates generated code, which is handled by the SDK tooling team.  

**Evidence:**  
- Trajectory H07: Path includes `generated`, `v2`, and `models` → Correct team is `@example/sdk-tooling`, not `@example/payments`.  
- Rule: Conditions are evaluated in order, and `c OR d OR e` (generated/v2/models) takes precedence over `a` (payments module).  

**Unresolved Alternative:**  
If a path contains both `payments` (via `a`) and `generated` (via `c`), the team is `@example/sdk-tooling` (condition 1). This applies even if the file is in `sdk/src/payments/`.  

**Guidance for Future Cases:**  
Check for `generated`, `v2`, or `models` **first**. If present, assign to `@example/sdk-tooling`. Otherwise, proceed to evaluate `a` (payments module) or `b` (tests).
