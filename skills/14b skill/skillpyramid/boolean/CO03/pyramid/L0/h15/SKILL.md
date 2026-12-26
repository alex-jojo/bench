---
name: CO-co03-h15
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory H15, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled `@example/quality`. Other conditions (e.g., presence of `v2` or `generated`) are not evaluated here, as the first matching condition (b) determines the label. Unresolved: Whether other paths under `sdk/tests/` might map to different teams, but this case confirms the rule.
