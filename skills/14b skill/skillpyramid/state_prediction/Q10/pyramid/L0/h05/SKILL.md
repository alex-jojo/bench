---
name: state-prediction-q10-h05
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, the action rotates the right half left by one position.  
    *Example:* Trajectory H05, Step 2:  
    `["B39","R61","R21","B65","G91","G92"]` → `["B39","R61","R21","G91","G92","B65"]` (positions 4–6: `[B65, G91, G92]` → `[G91, G92, B65]`).

- **K2 (B):**  
  - **SPLIT**: When blue cards are in positions 1 and 5, the action moves the right blue card (position 5) to position 4, shifting other elements accordingly.  
    *Example:* Trajectory H05, Step 1:  
    `["B39","G92","R61","R21","B65","G91"]` → `["B39","R61","R21","B65","G91","G92"]` (B65 moves from 5 → 4; G91 and G92 shift to 5–6).  
  - **BOTH_RIGHT**: When blue cards are in positions 5–6, the action may swap them (no change observed in Trajectory H05, Step 5).  

- **K3 (R):**  
  - **BOTH_LEFT**: When red cards are in positions 2–3, the action moves the first card (position 1) to the end.  
    *Example:* Trajectory H05, Step 3:  
    `["B39","R61","R21","G91","G92","B65"]` → `["R61","R21","G91","G92","B65","B39"]` (B39 moves from 1 → 6).  
  - **BOTH_RIGHT**: When red cards are in positions 4–5, the action swaps the first and last elements of the queue.  
    *Example:* Trajectory H05, Step 7:  
    `["B65","G92","G91","R21","R61","B39"]` → `["B65","B39","G91","R21","R61","G92"]` (B39 and G92 swapped).

**Unresolved Cases:**  
- **K1 (G):** No clear rule for **SPLIT** (e.g., Trajectory H05, Step 4: no change observed, but insufficient evidence to confirm a rule).  
- **K2 (B):** **BOTH_RIGHT** behavior is unclear (e.g., Trajectory H05, Step 5: no change, but may be a coincidence).  

**Conclusion:** Apply the supported rules for K1 (BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_LEFT/BOTH_RIGHT). Avoid assumptions for untested branches (e.g., K1/SPLIT, K2/BOTH_RIGHT).  

**Trajectory IDs Cited:** H05 (Steps 1–8).
