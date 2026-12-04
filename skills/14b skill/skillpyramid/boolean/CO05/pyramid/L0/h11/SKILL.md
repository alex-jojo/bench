---
name: CO-co05-h11
description: |
  **Skill Induction for Path-to-Team Mapping**
---

**Skill Induction for Path-to-Team Mapping**  
When a file path contains **any directory component matching `generated`**, `v2`, or `models` (regardless of depth), it is assigned to **`@example/sdk-tooling`**, even if it also falls under `sdk/src/payments/`. This overrides the `payments` module rule (condition a).  

**Supporting Evidence**:  
- Trajectory **H11** shows that `sdk/src/payments/v2/generated/...` (matching `v2` and `generated`) was incorrectly labeled `@example/payments`. The correct label is `@example/sdk-tooling` due to the presence of `generated` and `v2`.  

**Unresolved Alternatives**:  
- Could `generated`/`v2` directories in `sdk/tests/` also map to `@example/sdk-tooling`? Not yet confirmed.  
- Does `models` alone (without `generated`/`v2`) trigger `@example/sdk-tooling`? Possibly, but requires further testing.  

**Instance-Specific Guidance**:  
Prioritize checking for `generated`, `v2`, or `models` in the path before evaluating `payments` or `tests` directories.
