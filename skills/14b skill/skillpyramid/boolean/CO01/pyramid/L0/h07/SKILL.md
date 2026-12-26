---
name: CO-co01-h07
description: |
  Skill for Path-to-Team Mapping
---

```markdown
# Skill for Path-to-Team Mapping

**Observation**: Paths starting with `sdk/tests/payments/` (satisfying condition **a**) map to `@example/payments`, even if they contain other components like `v2` (condition **d**) or `generated` (condition **c**).

**Supporting Trajectory**: H07 confirms this pattern, as the path `sdk/tests/payments/v2/...` was correctly labeled `@example/payments`.

**Unresolved Alternatives**: 
- Could paths under `sdk/src/payments/` also map to `@example/payments`? (Not tested here)
- Does the presence of `models` (condition **e**) or `generated` (condition **c**) ever override condition **a**? (No evidence for this)

**Instance-Specific Guidance**: Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`). Later components like `v2` or `models` do not override this. Use `@example/payments` for any path matching `sdk/(src|tests)/payments/...`.
```
