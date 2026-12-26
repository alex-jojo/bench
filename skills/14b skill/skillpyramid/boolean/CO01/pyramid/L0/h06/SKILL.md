---
name: CO-co01-h06
description: |
  **Skill:**
---

**Skill:**  
If the file path starts with `sdk/tests/`, assign to `@example/quality`.  

**Supporting Evidence:**  
- Trajectory H06: Path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`, confirming that paths starting with `sdk/tests/` map to this team.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether paths under `sdk/src/` (but not `payments`) or other directories (e.g., `generated`, `v2`, `models`) map to other teams. Further observations are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
Prioritize the `sdk/tests/` prefix for `@example/quality`. For other paths, evaluate deeper directory components (e.g., `payments`, `generated`, `v2`, `models`) or filename extensions (e.g., `.py`) to determine ownership.
