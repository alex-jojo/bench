---
name: CO-co03-h02
description: |
  The observations establish that paths containing `v2` in their directory structure are labeled `@example/quality`, even when they also satisfy condition `a`. This suggests that the evaluation order of conditions prioritizes `v2` (condition `d`) over `a`. While the rules state conditions are evaluated in order, the example indicates that `d` (directory named `v2`) overrides `a` in this case. This creates ambiguity, as the rules do not explicitly prioritize `d` over `a`. The evidence rules out a direct mapping from `a` to `@example/payments` in this instance, highlighting an untested possibility that `d` might take precedence in certain contexts.
---

The observations establish that paths containing `v2` in their directory structure are labeled `@example/quality`, even when they also satisfy condition `a`. This suggests that the evaluation order of conditions prioritizes `v2` (condition `d`) over `a`. While the rules state conditions are evaluated in order, the example indicates that `d` (directory named `v2`) overrides `a` in this case. This creates ambiguity, as the rules do not explicitly prioritize `d` over `a`. The evidence rules out a direct mapping from `a` to `@example/payments` in this instance, highlighting an untested possibility that `d` might take precedence in certain contexts. 

**Skill:** If a path contains `v2` in any directory level, it is labeled `@example/quality`, overriding other conditions like `a`. This aligns with the example but requires further validation against other cases.
