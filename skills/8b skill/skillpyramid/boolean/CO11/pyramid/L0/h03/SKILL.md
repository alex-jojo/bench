---
name: CO-co11-h03
description: |
  The observation establishes that paths starting with `sdk/tests/payments/` (condition **a**) are assigned to `@example/payments`. This aligns with the correct label in the example. However, the rule does not exclude other possibilities for paths under `sdk/tests/` not meeting **a** (e.g., `sdk/tests/otherdir/...`). The skill is provisional and applies only to the observed case.
---

The observation establishes that paths starting with `sdk/tests/payments/` (condition **a**) are assigned to `@example/payments`. This aligns with the correct label in the example. However, the rule does not exclude other possibilities for paths under `sdk/tests/` not meeting **a** (e.g., `sdk/tests/otherdir/...`). The skill is provisional and applies only to the observed case. 

**Skill:**  
When a path starts with `sdk/tests/payments/`, the team is `@example/payments`. Other paths under `sdk/tests/` (e.g., `sdk/tests/otherdir/...`) may map to different teams, but this remains untested.
