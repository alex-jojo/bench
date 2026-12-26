---
name: CO-co11-h14
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), assign to `@example/payments` regardless of other factors like `generated` or `models` (conditions **c**/**e**). These directory components do not override the module ownership determined by **a**.  

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v1/generated/models/refund.ts` satisfies **a** (payments module) but also **c** and **e**. The incorrect submission of `@example/sdk-tooling` was ruled out, confirming that **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` would override **a** in other contexts (e.g., paths not under `payments`). Further data is needed to validate this hierarchy.  

**Future Guidance:**  
Prioritize **a** (payments module) first. Only apply **c**/**e** (generated/models) if **a** is false.
