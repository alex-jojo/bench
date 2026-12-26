---
name: CO-co02-h02
description: |
  Skill: Path Prefix Determines Team Ownership
---

### Skill: Path Prefix Determines Team Ownership

**Observation**:  
When a file path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments`. This is confirmed by trajectory **H02**, where the path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` was correctly labeled as `@example/payments`.

**Key Rule**:  
- **Condition a** is satisfied if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This takes precedence over other conditions (e.g., `generated`, `v2`, `models`) and determines the team as `@example/payments`.

**Unresolved Alternatives**:  
- If a path includes `generated`, `v2`, or `models` but does not start with `payments` (e.g., `sdk/src/models/...`), other conditions may apply. However, this case is not tested here.  
- The default team (if no conditions match) remains unspecified in this example.  

**Future Guidance**:  
Prioritize checking for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`. If matched, assign to `@example/payments`. Otherwise, evaluate deeper directory components for other conditions.
