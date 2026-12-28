---
name: CO-co10-h02
description: |
  The correct team for the path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` is determined by the first true condition in the ordered evaluation of the rules. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the team `@example/quality`.
---

The correct team for the path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` is determined by the first true condition in the ordered evaluation of the rules. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the team `@example/quality`. 

**Skill Induction**:  
The example confirms that paths starting with `sdk/tests/` are assigned to `@example/quality`. This is the first condition evaluated, overriding other potential matches (e.g., `payments` directory). The team assignment for `sdk/tests/` is consistent, though other conditions (like `v2` or `generated`) are not triggered here. This establishes that **paths starting with `sdk/tests/` always map to `@example/quality`**, but untested possibilities (e.g., `v2` or `generated` in other contexts) remain unresolved.  

**Instance-Specific Guidance**:  
- **Condition b** (`path starts with `sdk/tests/`) takes precedence over other conditions.  
- The team `@example/quality` is assigned to all paths starting with `sdk/tests/`, regardless of subsequent directories.  
- Unresolved alternatives: If `v2` or `generated` appear in paths, their impact remains unclear without further examples.  

**Skill**:  
If the path starts with `sdk/tests/`, assign to `@example/quality`. Otherwise, evaluate subsequent conditions in order.
