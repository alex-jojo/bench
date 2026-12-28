---
name: CO-co10-h16
description: |
  The correct team for the file path `sdk/tests/payments/v2/custom/models/refund.test.ts` is determined by evaluating the conditions in order. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the label `@example/quality`. The submitted label `@example/payments` was incorrect because the path, while in the `payments` directory, is explicitly in the `tests/` subdirectory, which aligns with quality assurance rather than the core `payments` module.
---

The correct team for the file path `sdk/tests/payments/v2/custom/models/refund.test.ts` is determined by evaluating the conditions in order. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the label `@example/quality`. The submitted label `@example/payments` was incorrect because the path, while in the `payments` directory, is explicitly in the `tests/` subdirectory, which aligns with quality assurance rather than the core `payments` module. 

**Skill:**  
The team is determined by the first matching condition:  
- **Condition b** (path starts with `sdk/tests/`) → `@example/quality`.  
- **Condition a** (payments directory after `sdk/src/` or `sdk/tests/`) is not the first true condition here.  
- **Condition d** (v2) and **e** (models) are secondary but do not override condition b.  

**Unresolved Alternative:**  
If the path were in `sdk/src/payments/` or `sdk/src/v2/models/`, the team might differ, but the `tests/` prefix unambiguously assigns it to `@example/quality`.  

**Instance-Specific Guidance:**  
Paths in `sdk/tests/` with `payments/` subdirectories are classified as `@example/quality` unless explicitly in `sdk/src/` or `sdk/tests/` with `generated/`/`v2/`/`models/` (which would trigger other conditions).
