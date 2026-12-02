---
name: CO-co07-h14
description: |
  The correct team for the file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` is determined by condition **b**, which checks if the path starts with `sdk/tests/`. Since this is true, the team is assigned to `@example/quality`.
---

The correct team for the file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` is determined by condition **b**, which checks if the path starts with `sdk/tests/`. Since this is true, the team is assigned to `@example/quality`.

**Skill Induction:**  
The observation confirms that when a file path begins with `sdk/tests/`, the team is `@example/quality`. This is the first true condition in the hierarchy, and no other conditions (like `v2` or `generated`) override it in this case. However, untested possibilities exist, such as paths in `sdk/tests/` with `v2` or `generated` directories, which might trigger different rules. The evidence rules out other teams in this specific case but leaves open the possibility of other conditions applying in different scenarios.  

**Instance-Specific Guidance:**  
- **Condition b** (`sdk/tests/`) directly maps to `@example/quality` in this case.  
- If the path includes `generated`, `v2`, or `models` directories, those conditions (c, d, e) would take precedence if condition b is false.  
- The filename ending in `.py` (condition f) is irrelevant here but would apply if conditions a–c are false.  

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. This is the first true condition in the hierarchy and overrides other potential rules (e.g., `v2`, `generated`). Unresolved alternatives include paths in `sdk/tests/` with additional directory components that might trigger different conditions.
