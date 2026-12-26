---
name: CO-co02-h11
description: |
  Provisional Skill for File Ownership Classification
---

```markdown
### Provisional Skill for File Ownership Classification

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains any of the directories `generated`, `v2`, or `models` at any depth, label the file as `@example/quality`.  

**Supporting Evidence:**  
- **Trajectory H11** confirms this rule: the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` satisfies both `b` (starts with `sdk/tests/`) and `c` (contains `generated`), triggering the `@example/quality` label.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a` for `payments` modules or `c`/`d`/`e` without `b`) may map to different teams (`@example/payments` or `@example/sdk-tooling`), but these are not yet validated by feedback.  
- The default `@example/core` remains untested in this instance.  

**Future Guidance:**  
Prioritize checking for `b` (test paths) and presence of `generated`, `v2`, or `models` to assign `@example/quality`. For non-test paths, evaluate `a` (payments modules) or other conditions.
```
