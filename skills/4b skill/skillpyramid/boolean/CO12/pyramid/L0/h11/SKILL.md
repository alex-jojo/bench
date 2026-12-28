---
name: CO-co12-h11
description: |
  The path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` is evaluated against the conditions. The key insight is that **condition c** (a directory component is `generated`) is true, but the order of evaluation must be reinterpreted. The path starts with `sdk/tests/` (condition b), but the presence of `generated` in the path (condition c) overrides this, as the conditions are evaluated in the order **a, c, d**.
---

The path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` is evaluated against the conditions. The key insight is that **condition c** (a directory component is `generated`) is true, but the order of evaluation must be reinterpreted. The path starts with `sdk/tests/` (condition b), but the presence of `generated` in the path (condition c) overrides this, as the conditions are evaluated in the order **a, c, d**. 

The correct team is determined by **condition c** (generated directory), mapping to `@example/sdk-tooling`. The submitted label `@example/quality` is incorrect, confirming that the team is `@example/sdk-tooling`.

**Skill:**  
If a file path contains a `generated` directory component, the team is `@example/sdk-tooling`. This overrides earlier conditions like `sdk/tests/` unless the path explicitly starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
**Instance-specific guidance:**  
- `generated` directories in paths override `sdk/tests/` unless `payments` is explicitly present.  
- Unresolved alternatives: `@example/core` or `@example/payments` if `generated` is not present but `v2` or `models` are in the path.
