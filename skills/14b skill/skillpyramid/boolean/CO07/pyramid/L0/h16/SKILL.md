---
name: CO-co07-h16
description: |
  Skill:
---

### Skill:  
**When the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.**  

**Observations from H16**:  
- The path `sdk/tests/payments/v1/...` satisfies **condition a** (directory after `sdk/tests/` is `payments`).  
- The submitted label `@example/sdk-tooling` was incorrect, confirming that **condition a** maps to `@example/payments`, not tooling.  
- **Unresolved**: Whether `@example/quality` or `@example/core` might apply in edge cases (e.g., files in `sdk/tests/` but not under `payments`).  

**Future Guidance**:  
- Prioritize **condition a** (payments module) over other conditions.  
- Avoid assuming test files (`*.test.ts`) automatically belong to `@example/quality` unless explicitly ruled by other conditions.  

**Alternative Possibilities**:  
- If a file is in `sdk/tests/` but **not** under `payments`, it might belong to `@example/quality` (untested in this example).
