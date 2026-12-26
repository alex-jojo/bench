---
name: state-prediction-r08-h06
description: |
  Provisional Skill for Instance
---

```markdown
### Provisional Skill for Instance

**Observed Rules:**

- **K1 (AB):**
  - When **AB is disconnected**, the button **adds CE** (a track not directly related to AB, but part of the goal).
  - When **AB is connected**, the button **removes BD** (a track connected to B, which is part of the inspection pair's station B).

- **K2 (CD):**
  - When **C and D are indirectly connected** (via B), the button **removes BC** (a track in the indirect path between C and D).

- **K3 (BE):**
  - When **B and E are directly connected**, the button **removes BE** (the direct track between them).

**Applicability:**
- These rules apply to the observed trajectory H06. For example:
  - In step 3, pressing **K1** when AB was disconnected added **CE** (goal track).
  - In step 5, pressing **K1** when AB was connected removed **BD** (a track connected to B).

**Unresolved Cases:**
- The rule for **K1** when AB is disconnected (adding CE) is specific to this trajectory and may not generalize without further evidence.
- The removal of **BD** in step 5 (K1) is unexplained by the inspection pair (AB) and requires further observation.

**Evidence:**
- Trajectory H06 confirms the above patterns. For example:
  - **K2** in step 1: C–D indirect → removed BC.
  - **K3** in step 2: B–E direct → removed BE.
  - **K1** in step 3: AB disconnected → added CE.
  - **K1** in step 5: AB connected → removed BD.

**Note:** This skill is provisional and based on the single trajectory. Further data is needed to confirm or refine these rules.
```
