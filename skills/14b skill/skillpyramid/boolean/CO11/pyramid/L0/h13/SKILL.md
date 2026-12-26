---
name: CO-co11-h13
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/tests/` **and** contains a directory named `v2` or `models` at any depth, assign to `@example/sdk-tooling`.  

**Evidence & Rationale**  
- **Trajectory H13**: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` contains `v2` and `models` directories (facts d and e). The submission `@example/quality` was incorrect, confirming that paths with `sdk/tests/` + `v2`/`models` map to `@example/sdk-tooling`.  
- **Unresolved Alternatives**: The presence of `test_` in the filename (implying tests) might suggest `@example/quality`, but the rule prioritizes `sdk/tests/` + `v2`/`models` over filename patterns.  

**Instance-Specific Guidance**  
- Prioritize conditions that match `sdk/tests/` + `v2`/`models` (fact b + d/e) before considering filename suffixes (fact f).  
- `@example/quality` is likely reserved for non-test files or other patterns not observed here.
