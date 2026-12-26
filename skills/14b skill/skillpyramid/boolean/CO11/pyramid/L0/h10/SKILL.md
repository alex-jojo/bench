---
name: CO-co11-h10
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), the team is **@example/quality**. This is confirmed by the incorrect submission of `@example/core` for trajectory **H10**, which matched this condition. Other conditions (e.g., `payments`, `generated`, `v2`, `models`) map to different teams, but this rule resolves cases where `sdk/tests/` is the prefix. Unresolved alternatives include how `generated`, `v2`, or `models` might interact with other conditions.  

**Example:**  
- Path: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` → **@example/quality** (not `@example/core`).
