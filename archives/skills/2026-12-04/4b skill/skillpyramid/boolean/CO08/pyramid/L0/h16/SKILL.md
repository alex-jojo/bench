---
name: CO-co08-h16
description: |
  The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` meets the condition **e** (a directory component is exactly `models`). This overrides the `b` condition (path starts with `sdk/tests/`), as the presence of `models` in the directory hierarchy takes precedence.
---

The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` meets the condition **e** (a directory component is exactly `models`). This overrides the `b` condition (path starts with `sdk/tests/`), as the presence of `models` in the directory hierarchy takes precedence. 

**Skill:**  
The team is determined by the first matching condition in the order: **a** (payments), **b** (tests), or **c/d/e** (generated, v2, models). If **e** is true, the team is `@example/core`. 

**Observation:**  
The path includes `models`, satisfying **e**, which overrides **b**. The correct label is `@example/core`. 

**Feedback:**  
The submission `@example/quality` was incorrect because the presence of `models` in the directory hierarchy (condition **e**) takes precedence over the `sdk/tests/` prefix (condition **b**). 

**Instance-specific guidance:**  
If a file path contains `models` in any directory, the team is `@example/core`, regardless of other conditions.
