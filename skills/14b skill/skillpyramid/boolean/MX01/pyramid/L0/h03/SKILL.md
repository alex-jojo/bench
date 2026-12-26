---
name: MX-mx01-h03
description: |
  Skill for Future Cases
---

### Skill for Future Cases
**When the customer's business is affected (b) and a workaround exists (¬c), or a deadline is stated (d) with urgent action requested (f), prioritize as P0.**

**Observations from H03:**
- **b is true** (customer work is blocked).
- **c is false** (workaround exists).
- **d is true** (deadline by 09:00 on 11/10).
- **f is true** (explicit request for urgent action).

**Condition Evaluation:**
- **Condition 2**: `(b AND ¬c) OR (d AND f)` is true because both `(b AND ¬c)` and `(d AND f)` are true.
- This triggers **P0** priority.

**Unresolved Alternatives:**
- Could a workaround (¬c) mitigate urgency? The policy does not explicitly override urgency if `b` or `d AND f` are true. This remains ambiguous but aligns with the current rule.

**Instance-Specific Guidance:**
- Even with a workaround, if the customer is blocked (`b`) or a deadline with urgency is stated (`d AND f`), escalate to **P0**.
