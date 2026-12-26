---
name: CO-co02-h03
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**

**Observation:**  
In trajectory H03, the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was correctly labeled `@example/payments`. This path satisfies:  
- **Condition b** (`starts with sdk/tests/`)  
- **Fact c** (`contains "generated"` directory)  

**Rule Induction:**  
When a file is in `sdk/tests/` **and** contains the `generated` directory component (fact c), it maps to `@example/payments`. This overrides other potential mappings (e.g., `quality` or `core`) because the first true condition in the evaluation order determines the label.  

**Unresolved Alternatives:**  
- If a file in `sdk/tests/` lacks `generated` but has `models` (fact e), it may map to `@example/quality` (via condition 2: `e OR d`).  
- Files ending in `.py` (fact f) map to `@example/sdk-tooling` (condition 3).  

**Instance-Specific Guidance:**  
Prioritize checking for `sdk/tests/` **and** `generated` (condition 1) before evaluating `models` or `v2` (condition 2). Default to `@example/core` only if none of the conditions apply.  

**Example:**  
- `sdk/tests/.../generated/...` → `@example/payments`  
- `sdk/tests/.../models/...` → `@example/quality`  
- `sdk/src/payments/...` → `@example/payments` (via condition a)
