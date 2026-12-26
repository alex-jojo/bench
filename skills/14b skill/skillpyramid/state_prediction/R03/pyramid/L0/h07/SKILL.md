---
name: state-prediction-r03-h07
description: |
  Provisional Skill for Trajectory H07
---

```markdown
### Provisional Skill for Trajectory H07

**Observed Rules:**

1. **K3 (BE):**
   - **Direct (BE exists):** Removes BE (e.g., Step 1: `["AB","AD","BC","BE"]` → `["AB","AD","BC"]`).
   - **Disconnected (no BE or path):** Adds DE (e.g., Step 2: `["AB","AD","BC"]` → `["AB","AD","BC","DE"]`).
   - **Indirect (B-E connected via C-D-E):** Removes CD (e.g., Step 4: `["AB","AD","BC","CD","DE"]` → `["AB","AD","CD","DE"]`).

2. **K2 (CD):**
   - **Disconnected (no CD):** Adds CD (e.g., Step 3: `["AB","AD","BC","DE"]` → `["AB","AD","BC","CD","DE"]`).

3. **K1 (AB):**
   - **Direct (AB exists):** Removes AD (e.g., Step 5: `["AB","AD","CD","DE"]` → `["AB","CD","DE"]`).

**Unresolved Cases:**
- The rule for **K1** (removing AD) is based on a single observation and may not generalize.
- The **K3** rule for indirect relationships (removing CD) is specific to the path `B-C-D-E` in this trajectory. Alternative edits (e.g., removing other tracks) are untested.
- No evidence supports rules for **K3** when the relationship is indirect but involves different paths (e.g., B-A-D-E).

**Applicability:**
- Rules are derived from the trajectory’s steps and apply to the observed states. Further data is needed to confirm generalizability.
```
