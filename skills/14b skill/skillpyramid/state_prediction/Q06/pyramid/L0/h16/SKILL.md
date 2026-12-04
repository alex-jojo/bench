---
name: state-prediction-q06-h16
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Observed Rules:**
- **K2 (B)**: When the two B cards are **split** (one in first half, one in second), pressing K2 moves them to **both in the first half** (observed in step 3 of trajectory H16). However, this may not apply universally (e.g., step 1 shows split → split, not both in first half).
- **K3 (R)**: When the two R cards are **BOTH_RIGHT**, pressing K3 moves them **leftward** (e.g., step 4: positions 5–6 → 4–5; step 5: positions 4–5 → 4–6). This suggests a leftward shift, but exact rules vary.
- **K1 (G)**: When the two G cards are **split**, pressing K1 does not alter their positions (observed in step 2 of H16), but other card movements occur (e.g., B65 and R29 swapped).

**Unresolved Cases:**
- K2's behavior when B cards are split is **partially confirmed** (step 3) but **not universally validated** (step 1).
- K3's rule for BOTH_RIGHT is **partially supported** by steps 4–5, but the exact mechanism (e.g., shifting or swapping) remains ambiguous.
- K1's effect on non-G cards (e.g., B, R) is **untested** in this trajectory.

**Applicability:**
- Use K2 to consolidate split B cards into the first half (step 3).
- Use K3 to shift R cards leftward when BOTH_RIGHT (steps 4–5).
- Avoid assuming K1 affects G cards directly; observe other card movements. 

**Citations:**
- Trajectory H16: Steps 1–7 (observed transitions).
