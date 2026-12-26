---
name: state-prediction-r08-h17
description: |
  Provisional Skill for Button Actions
---

```markdown
### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**
  - *If the relationship between A and B is direct (track AB exists), press K1 removes AB.*  
    - Observed in **step 5** (before: AB present; after: AB removed).
  - *If the relationship between A and B is indirect (connected via other stations), press K1 adds AB.*  
    - Observed in **step 4** (before: A-B connected via E-D-B; after: AB added).

- **K3 (BE):**
  - *If the relationship between B and E is direct (track BE exists), press K3 removes BE.*  
    - Observed in **step 1** (before: BE present; after: BE removed).

**Unresolved Cases:**
- **K1 (AB):** When the relationship is disconnected (no path between A and B), the action is ambiguous. In **step 2**, pressing K1 added CE instead of AB, suggesting a rule unrelated to the inspection pair. This remains untested and unresolved.
- **K2 (CD):** When the relationship is disconnected (C-D not connected), **step 3** added DE (not CD). When the relationship is direct (CD exists), **step 7** added AC instead of removing CD. This contradicts the expectation of toggling the inspection pair’s track and requires further data to clarify.

**Conclusion:**  
The skill supports toggling the inspection pair’s track (AB for K1, BE for K3) based on the relationship (direct → remove, indirect → add). However, K1’s action in disconnected states and K2’s inconsistent edits remain unexplained by the observed trajectory.
```
