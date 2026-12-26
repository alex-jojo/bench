---
name: CO-co04-h16
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign **@example/payments**. This takes precedence over other conditions.  

**Observations from H16:**  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- Condition **a** is true (immediately after `sdk/tests/` is `payments`).  
- The incorrect submission of `@example/quality` (Condition **b**) was ruled out, confirming that **a** overrides **b**.  

**Unresolved Alternatives:**  
- No evidence yet links `generated`, `v2`, or `models` to `@example/sdk-tooling` in this instance.  
- Default `@example/core` remains untested.  

**Future Guidance:**  
Prioritize Condition **a** (payments module) > Condition **b** (tests) > Condition **c/d/e** (generated/v2/models). Use `@example/core` only when none apply.
