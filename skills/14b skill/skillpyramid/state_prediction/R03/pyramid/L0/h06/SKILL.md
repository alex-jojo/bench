---
name: state-prediction-r03-h06
description: |
  Provisional Skill for Button Actions
---

```markdown
# Provisional Skill for Button Actions

**Observed Rules:**

1. **K1 (AB):**
   - **If AB is indirect** (connected via other stations): Pressing K1 removes a track that is part of the path between A and B.
     - *Evidence:* In trajectory H06, step 1: AB was indirect (via E), and pressing K1 removed BE (part of the path B-E-A).
   - **If AB is disconnected** (no path): Pressing K1 adds a track connecting A to a station connected to B.
     - *Evidence:* In trajectory H06, step 2: AB was disconnected, and pressing K1 added AC (A connected to C, which is connected to B).

2. **K3 (BE):**
   - **If BE is indirect** (connected via other stations): Pressing K3 removes a track that is part of the path between B and E.
     - *Evidence:* In trajectory H06, step 3: BE was indirect (via C and A), and pressing K3 removed BC (part of the path B-C-A-E).

3. **K2 (CD):**
   - **If CD is disconnected** (no path): Pressing K2 may add the direct track CD.
     - *Evidence:* In trajectory H06, step 6: CD was disconnected, and pressing K2 added CD.
   - *Unresolved:* In step 4 of H06, CD was disconnected, but pressing K2 removed BD (connected to D). This inconsistency suggests the rule for K2 is not fully determined and requires further data.

**Unresolved Cases:**
- K2's behavior when CD is disconnected (step 4 vs. step 6) is inconsistent. The edit may depend on other factors (e.g., presence of specific tracks) not captured by the relationship alone.

**Applicability:**
- Rules for K1 and K3 are supported by the trajectory evidence. K2's rule requires more observations to confirm.
```
