---
name: CO-co04-h03
description: |
  The correct team for the file path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is determined by the following logic:
---

The correct team for the file path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is determined by the following logic:

1. **Condition b** is satisfied because the path starts with `sdk/tests/`. This directly maps to the label `@example/quality` per the rules.  
2. **Condition a** (payments module) and **conditions c/d/e** (directories like `generated`, `v2`, or `models`) are not checked because condition b is true and takes precedence.  
3. The filename ends with `.ts`, but this does not affect the team assignment since the rules prioritize directory structure over filename extensions.

**Skill Induction**:  
If a file path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the example where `sdk/tests/...` explicitly satisfies condition b. Other conditions (e.g., `generated`, `v2`, or `models` directories) are irrelevant here due to the priority of condition b.  

**Instance-Specific Guidance**:  
- Always check condition b first.  
- If `sdk/tests/` is present, the team is `@example/quality` regardless of deeper directories or filenames.  
- Unresolved alternatives: If the path starts with `sdk/src/payments/`, condition a would apply, but this case is not tested here.  

**Skill**:  
If the path starts with `sdk/tests/`, the team is `@example/quality`.
