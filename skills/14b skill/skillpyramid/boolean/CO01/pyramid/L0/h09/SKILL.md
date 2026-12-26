---
name: CO-co01-h09
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a path starts with `sdk/tests/` **and** contains either `generated` or `v2` in any directory component, the team is `@example/quality`.  

**Supporting Evidence:**  
- **Trajectory H09**: Path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfies both `b` (starts with `sdk/tests/`) and `c`/`d` (contains `generated` and `v2`). The correct label was `@example/quality`.  

**Unresolved Alternatives:**  
- The exact conditions for other teams (e.g., `@example/sdk-tooling`, `@example/core`) are not fully determined by this single example.  
- The role of `e` (directory `models`) or `f` (filename ends in `.py`) in other cases remains untested.  

**Instance-Specific Guidance:**  
- Prioritize `b` (tests directory) with `c` or `d` (generated/v2) for `@example/quality`.  
- If no match, evaluate other conditions (e.g., `a` for `@example/payments`) or default to `@example/core`.
