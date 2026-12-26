---
name: CO-co01-h04
description: |
  **Skill:**
---

**Skill:**  
If a file path contains any of `generated`, `v2`, or `models` directories (at any depth), it belongs to **@example/sdk-tooling**. This overrides the default `@example/core` label.  

**Evidence from H04:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `v2`, `generated`, and `models` (all satisfy c, d, e).  
- Rule a (payments) and b (tests) are false.  
- The first true condition (c/d/e) maps to **@example/sdk-tooling**, not **@example/core**.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `@example/quality` or `@example/payments`) in this case, but the presence of c/d/e takes precedence.  

**Future Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory depth. Use **@example/sdk-tooling** for these cases.
