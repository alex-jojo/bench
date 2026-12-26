---
name: CO-co04-h07
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

When a file path includes `generated`, `v2`, and `models` directories (at any depth), it belongs to **@example/sdk-tooling**, overriding earlier conditions like `sdk/src/payments/`. This is because generated code (e.g., auto-generated models) is typically managed by tooling teams rather than business modules.

**Evidence from Trajectory H07:**  
- Path: `sdk/src/payments/v2/generated/models/refund.py`  
- Matches `generated`, `v2`, and `models` (conditions c, d, e).  
- Correct label: **@example/sdk-tooling** (not `@example/payments`).  

**Unresolved Alternatives:**  
- No evidence rules out other combinations (e.g., `generated` + `.py` for `@example/quality`).  
- Prioritize conditions in order: check for `sdk/tests/` (b) → generated/v2/models (c/d/e) → `sdk/src/payments/` (a).  

**Instance-Specific Guidance:**  
Always evaluate conditions in the order:  
1. `sdk/tests/` (b) → `@example/quality`  
2. Presence of `generated`, `v2`, or `models` (c/d/e) → `@example/sdk-tooling`  
3. `sdk/src/payments/` (a) → `@example/payments`  
Default: `@example/core` if none apply.
