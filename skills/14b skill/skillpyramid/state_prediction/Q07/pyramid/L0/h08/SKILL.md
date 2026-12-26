---
name: state-prediction-q07-h08
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**
  - **BOTH_RIGHT:** Move the left B card to position 2 (e.g., step H08-2: B31 from pos4 → pos2).
  - **SPLIT:** Move the right B card to position 4 (e.g., step H08-3: B42 from pos5 → pos4; step H08-6: B31 from pos5 → pos4).

- **K2 (R):**
  - **BOTH_RIGHT:** Move both R cards up by one position, and the card before them (pos3) to the end (e.g., step H08-4: R19/R16 from pos5/6 → pos4/5; B42 from pos3 → pos6).

- **K3 (G):**
  - **BOTH_LEFT:** Swap the two G cards and move the second one to the end (e.g., step H08-1: G34/G82 from pos2/3 → pos1/2; step H08-5: G34/G82 from pos1/2 → G82 at pos1, G34 at pos6).

**Unresolved Cases:**
- **K3 (G):** The rule for **BOTH_LEFT** appears inconsistent (e.g., step H08-1 vs. H08-5). Further data is needed to confirm if this is a deterministic pattern or a one-time anomaly.

**Evidence:**
- Trajectory H08 confirms the above rules for K1 (BOTH_RIGHT/SPLIT), K2 (BOTH_RIGHT), and K3 (BOTH_LEFT) in specific contexts.
- Failed attempts (e.g., not reaching the goal) do not contradict these rules, as intermediate steps align with the observed behavior.
