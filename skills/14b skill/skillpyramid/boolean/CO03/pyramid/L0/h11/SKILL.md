---
name: CO-co03-h11
description: |
  Provisional Skill for Path-to-Team Assignment
---

```markdown
### Provisional Skill for Path-to-Team Assignment

**Observation**: When a file path starts with `sdk/tests/` and contains any directory named `generated`, `v2`, or `models` at any depth, the team is `@example/sdk-tooling`.

**Supporting Evidence**:  
- **Trajectory H11**: Path `sdk/tests/payments/v2/custom/models/test_refund.py` includes `v2` and `models` directories, satisfying the condition. The correct label was `@example/sdk-tooling`.

**Unresolved Alternatives**:  
- The rule does not exclude other possibilities (e.g., paths with `payments` and `.py` files might still fall under `@example/payments` if condition 1 is prioritized). However, in this instance, condition 2 took precedence.

**Instance-Specific Guidance**:  
- Prioritize checking for `sdk/tests/` (condition b) and the presence of `generated`, `v2`, or `models` (conditions c, d, e). If met, assign `@example/sdk-tooling`.  
- If no match, apply other conditions or the default `@example/core`/`@example/quality` as needed.
```
