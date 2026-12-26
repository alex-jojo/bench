---
name: CO-co07-h15
description: |
  Provisional Skill with Shared Payment Team Mapping
---

### Provisional Skill

**Rule:** [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments` or `sdk/tests/payments` | provides: team assignment for payments module]

**Supporting Evidence:**  
- Trajectory **H15**: The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies the condition for `sdk-path-to-payments-team`, which correctly maps to `@example/payments` despite containing `generated` directories.

**Unresolved Alternatives:**  
- It is unclear how conditions **b**, **c/d/e**, or the default map to other labels (e.g., `@example/quality`, `@example/sdk-tooling`, `@example/core`). Further observations are needed to disambiguate these cases.  

**Instance-Specific Guidance:**  
- Delegation to `sdk-path-to-payments-team` handles all `payments` module path evaluations unconditionally.  
- For non-payments paths, additional rules would need to be implemented separately.
