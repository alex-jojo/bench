---
name: state-prediction-r07-h05
description: |
  Skill: Button Actions and Track Relationships
---

### Skill: Button Actions and Track Relationships

**Observed Rules:**
- **K1 (AB)**: Adds the track **CE** when pressed. (Observed in trajectory H05, step 1)
- **K2 (CD)**: Toggles the **CD** track (adds/removes it). (Observed in trajectory H05, step 4)
- **K3 (BE)**: Toggles the **BE** track (adds/removes it). (Observed in trajectory H05, steps 2 and 3)

**Classifications Before Press:**
- **H05, step 1 (K1)**: AB is **direct** (track exists).
- **H05, step 2 (K3)**: BE is **disconnected** (track does not exist).
- **H05, step 3 (K3)**: BE is **direct** (track exists).
- **H05, step 4 (K2)**: CD is **direct** (track exists).

**Unresolved Cases:**
- The action of **K1** (AB) adding **CE** (not part of the AB pair) contradicts the inspection_pairs mapping. This suggests an untested possibility or an error in the trajectory data. No evidence rules this out yet.
- **K1**'s behavior (adding CE) is inconsistent with the expected toggle of AB. This requires further testing to confirm whether the button affects the pair or another track.
