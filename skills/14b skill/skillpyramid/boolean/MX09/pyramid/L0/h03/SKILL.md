---
name: MX-mx09-h03
description: |
  Skill: Executive Urgency Overriding Standard Conditions
---

### Skill: Executive Urgency Overriding Standard Conditions

**Observations:**
- **e (sender is executive) and f (explicit urgent request)** are both **true** in this email.
- **a (service failure), b (customer impact), c (no workaround), d (deadline)** are all **false**.

**Provisional Rule:**
If the sender is an executive **and** explicitly requests urgent action (e AND f), the priority is **P2**, even if other conditions (a, b, c, d) are false.

**Unresolved Alternatives:**
- It is unclear whether **e AND f** alone is sufficient for P2, or if additional conditions (e.g., deadline proximity) might elevate it to P0. This case does not test scenarios where **a AND b** (service failure + customer impact) are true, which could override e AND f.

**Supporting Trajectory ID:** H03
