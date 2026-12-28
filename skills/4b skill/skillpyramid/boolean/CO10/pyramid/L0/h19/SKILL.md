---
name: CO-co10-h19
description: |
  The example demonstrates that when a file path contains a directory component `v2` (condition d), the team is determined as `@example/sdk-tooling`, overriding other conditions like `a` (payments after `sdk/src`). This indicates that the evaluation order prioritizes `b` (tests), then `c/d/e` (generated, v2, models), and finally `a` (payments). The presence of `v2` in the path directly maps to the `sdk-tooling` team, even if other conditions are also met.
---

The example demonstrates that when a file path contains a directory component `v2` (condition d), the team is determined as `@example/sdk-tooling`, overriding other conditions like `a` (payments after `sdk/src`). This indicates that the evaluation order prioritizes `b` (tests), then `c/d/e` (generated, v2, models), and finally `a` (payments). The presence of `v2` in the path directly maps to the `sdk-tooling` team, even if other conditions are also met.

**Skill:**  
If a file path contains a directory component `v2`, the team is `@example/sdk-tooling`. This overrides other conditions like `a` (payments after `sdk/src`) or `b` (tests). The presence of `v2` in any directory component (e.g., `v2/generated/`) explicitly assigns the team to `@example/sdk-tooling`, regardless of other potential conditions.  

**Unresolved Alternative:**  
The example does not clarify whether `v2` is the only directory component that triggers `sdk-tooling`, or if other components like `generated` or `models` also apply. However, the presence of `v2` in this case definitively maps to `sdk-tooling`.  

**Instance-Specific Guidance:**  
Check for the presence of `v2` in any directory component first. If found, assign `@example/sdk-tooling`. If not, evaluate other conditions in order.
