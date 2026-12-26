---
name: state-prediction-q10-h07
description: |
  **Skill for Q10:**
---

**Skill for Q10:**

- **K2 (B):** When both B cards are in the right half (positions 4–6), pressing K2 moves the leftmost B to the front. (Observed in H07 step 1: B3 moved from position 4 to 1.)
- **K3 (R):** When R cards are split (one in left half, one in right half), pressing K3 swaps their positions. (Observed in H07 steps 2–4: e.g., R6 and R66 moved between positions 2–4 and 3–5, but exact mechanism requires further testing.)
- **K1 (G):** When both G cards are in the left half (positions 1–3), pressing K1 shifts them right by one position. When split (e.g., G55 in position 1 and G33 in position 3), pressing K1 moves the leftmost G to the front. (Observed in H07 steps 5 and 7: G55 moved from position 1 to 2, and G55 moved from position 3 to 1.)

**Unresolved Cases:**  
- K3's behavior when R cards are in BOTH_LEFT or BOTH_RIGHT (not tested in H07).  
- K2's behavior when B cards are split (not tested in H07).  
- K1's behavior when G cards are split but not in the observed configuration (e.g., one in position 2 and one in 5).  

**Note:** H07's steps did not reach the goal, but individual key actions align with the above rules. Further testing is needed to confirm consistency.
