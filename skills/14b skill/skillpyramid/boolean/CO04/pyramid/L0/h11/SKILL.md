---
name: CO-co04-h11
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, **condition a** is triggered, assigning ownership to `@example/payments`. This overrides other potential conditions (e.g., `v1`, `custom`, or `.ts` filename) because the rule explicitly prioritizes the immediate `payments` directory after `sdk/src` or `sdk/tests`.

**Supporting Trajectory:**  
- **H11**: The path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition a (immediate `payments` directory after `sdk/src`). The correct team is `@example/payments`, not `@example/core` as submitted.

**Unresolved Alternatives:**  
- If a file path includes `generated`, `v2`, or `models` **and** falls under `sdk/src/payments/`, condition a still takes precedence. These other conditions (c, d, e) are **not evaluated** once a is true.  
- No evidence yet confirms whether `@example/core` applies to files outside `payments` directories (e.g., in `sdk/src/other_modules/`).  

**Instance-Specific Guidance:**  
Always check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` first. If so, assign `@example/payments` immediately, ignoring deeper directories or file extensions.
