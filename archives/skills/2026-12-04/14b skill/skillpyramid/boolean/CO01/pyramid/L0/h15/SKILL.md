---
name: CO-co01-h15
description: |
  **Skill:**
---

**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), the team is **@example/core**, regardless of other directory components like `models` or `v1`. This overrides other conditions. For example, in `sdk/src/payments/v1/models/refund.ts`, the presence of `payments` in the immediate parent directory of `sdk/src/` maps directly to **@example/core**.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `payments` directories under `sdk/tests/` also map to **@example/core** (only `sdk/src/` was tested in this case).  
- No data yet on how `generated`, `v2`, or `models` interact with `payments` in deeper paths (e.g., `sdk/src/payments/generated/models/...`).  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` under `sdk/src/` or `sdk/tests/`) as the primary rule for labeling **@example/core**. Do not defer to `models` or `v2` in this case.
