---
name: CO-co08-h02
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
When a file path includes the directory `models` (fact `e` is true), and neither the `payments` directory (fact `a`) nor the `sdk/tests/` prefix (fact `b`) is present, the correct label is `@example/sdk-tooling`.  

**Supporting Trajectory:**  
- **H02**: Path `sdk/src/orders/v1/custom/models/dispatch.ts` contains `models` (fact `e`), and neither `payments` (a) nor `sdk/tests/` (b) are present. The label `@example/sdk-tooling` was confirmed as correct.  

**Unresolved Alternatives:**  
- The presence of `models` (e) alone does not definitively rule out other labels (e.g., `@example/core` as a default). Further evidence is needed to confirm whether `models` always maps to `@example/sdk-tooling` or if exceptions exist (e.g., nested `models` in other contexts).  

**Instance-Specific Guidance:**  
- Prioritize `e` (directory `models`) when evaluating paths not matching `a` or `b`.  
- If `e` is true, assign `@example/sdk-tooling` unless additional rules override it.
