---
name: CO-co03-h03
description: |
  Provisional Skill for Path-to-Team Mapping
---

```markdown
# Provisional Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/` are labeled `@example/quality` (confirmed by H03).  

**Rule**:  
1. If the path starts with `sdk/tests/` → `@example/quality`  
2. Else if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → `@example/payments`  
3. Else if any directory component is `generated`, `v2`, or `models` → `@example/sdk-tooling`  
4. Default → `@example/core`  

**Evidence**:  
- H03 confirms `sdk/tests/...` maps to `@example/quality`  
- Unresolved: How `sdk/src/payments/...` vs `sdk/tests/payments/...` differ in team ownership (both satisfy condition 1 and 2, but order of evaluation may override)  
- Alternative: Could `filename ending with .py` (fact f) influence team, but no feedback exists to confirm.  
```
