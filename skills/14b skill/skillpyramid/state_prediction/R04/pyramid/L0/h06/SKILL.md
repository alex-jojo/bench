---
name: state-prediction-r04-h06
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rules from Trajectory H06:**

1. **K3 (BE)**
   - **If BE is disconnected** (no route between B and E): **Add DE**.
   - **If BE is indirectly connected** (e.g., via D and C): **Add AC**.
   - *Evidence*: Step 1 (disconnected → DE added), Step 2 (indirect → AC added).

2. **K1 (AB)**
   - **If AB is direct** (track AB exists): **Add CE**.
   - *Evidence*: Step 3 (AB direct → CE added).

3. **K2 (CD)**
   - **If CD is direct** (track CD exists): **Remove AB**.
   - *Evidence*: Step 4 (CD direct → AB removed).

**Applicability & Unresolved Cases:**
- These rules apply **only to the observed states** in H06. For example, K3’s effect on BE (disconnected → DE) and (indirect → AC) may not generalize beyond this trajectory.
- **Unresolved**: Why specific tracks (DE, AC, CE) are targeted instead of tracks directly involving the inspection pair (e.g., BE, AB, CD). Alternative explanations (e.g., heuristic-based track selection) remain possible without further data.

**Citations:**
- Trajectory H06: Steps 1–4 confirm the above rules. The terminal reward (1) validates the goal was reached via these edits.
