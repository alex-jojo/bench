---
name: state-prediction-q05-h05
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**
- **K2 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K2 swaps the first red card (position 1) with the last blue card (position 6), and the second red card (position 3) moves to position 4.  
  *Evidence: Step 1 of H05 (before: R88 at 1, R52 at 3 → after: R88 at 2, R52 at 4; B36 at 1).*

- **K3 (G) - SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K3 swaps the green cards to positions 4 and 6.  
  *Evidence: Step 2 of H05 (before: G93 at 2, G88 at 5 → after: G93 at 4, G88 at 6).*

- **K3 (G) - BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K3 swaps the first green card (position 4) with the third card (position 3) and the second green card (position 6) remains.  
  *Evidence: Step 3 of H05 (before: G93 at 4, G88 at 6 → after: G93 at 1, G88 at 6).*

- **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 moves the right blue card (position 5) to position 3.  
  *Evidence: Step 4 of H05 (before: B32 at 5 → after: B32 at 3).*

- **K1 (B) - BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K1 leaves the queue unchanged.  
  *Evidence: Step 7 of H05 (no change after pressing K1 with B32 and B36 in positions 1–2).*

**Unresolved Cases:**
- **K2 (R) - SPLIT**: No observed effect (trajectory does not test this case).
- **K3 (G) - BOTH_LEFT**: No observed effect (trajectory does not test this case).
- **K1 (B) - BOTH_RIGHT**: No observed effect (trajectory does not test this case).

**Applicability:**  
Use the tested rules for their respective cases. Avoid assuming effects for untested scenarios (e.g., K2 on split reds).  

**Trajectory Evidence:**  
- H05: Steps 1–7 (observed transitions for K2, K3, K1 in specific cases).
