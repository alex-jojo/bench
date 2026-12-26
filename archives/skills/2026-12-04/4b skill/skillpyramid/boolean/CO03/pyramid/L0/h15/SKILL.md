---
name: CO-co03-h15
description: |
  The file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies **condition b** (the path starts with `sdk/tests/`), which directly maps to the team `@example/quality`.
---

The file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` satisfies **condition b** (the path starts with `sdk/tests/`), which directly maps to the team `@example/quality`. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the correct feedback for this observation. However, other conditions (e.g., `v2` in the path) are untested and could potentially conflict if evaluated in a different order. 

**Unresolved Alternatives:**  
- If the path had a `generated` directory or `models` directory, it might trigger a different condition.  
- The presence of `v2` (condition d) is not explicitly tied to a team in the current rules, so its impact remains unclear without further data.  

**Instance-Specific Guidance:**  
Prioritize **condition b** (path starts with `sdk/tests/`) as the first check. If it is true, use `@example/quality`. Other conditions (c, d, e) are secondary and require explicit validation.
