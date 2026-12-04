---
name: state-prediction-q10-h01
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**
1. **K2 (B) - Split Case:** When the two blue cards are split (one in left half, one in right), pressing **K2** moves the left blue card to the **middle of the left half (position 2)** and the right blue card to the **middle of the right half (position 5)**.  
   - *Evidence:* Trajectory H01, Step 1: `["R6","G55","B3","R66","G33","B56"]` → `["R6","B3","R66","G33","B56","G55"]`.  
   - *Unconfirmed:* Step 5 shows a different movement (`["G33","B3","R66","B56","G55","R6"]` → `["G33","R66","B56","G55","R6","B3"]`), but this may reflect a different configuration or an untested edge case.

2. **K1 (G) - Split Case:** When the two green cards are split, pressing **K1** moves the left green card to the **middle of the right half (position 5)** and the right green card to the **end of the right half (position 6)**.  
   - *Evidence:* Trajectory H01, Step 2: `["R6","B3","R66","G33","B56","G55"]` → `["R6","B3","R66","B56","G55","G33"]`.  
   - *Unconfirmed:* No other splits for K1 are observed in this trajectory.

3. **K3 (R) - BOTH_LEFT Case:** When both red cards are in the left half, pressing **K3** swaps their positions to the **middle of the left half (position 2)** and the **end of the right half (position 6)**.  
   - *Evidence:* Trajectory H01, Step 3: `["R6","B3","R66","B56","G55","G33"]` → `["B3","R66","B56","G55","G33","R6"]`.  
   - *Unconfirmed:* No other BOTH_LEFT cases for K3 are observed.

**Unresolved Cases:**
- **K2 (B) - Split Case:** The movement in Step 5 (`["G33","B3","R66","B56","G55","R6"]` → `["G33","R66","B56","G55","R6","B3"]`) does not align with the earlier pattern, suggesting a potential variation or untested scenario.  
- **K3 (R) - Split Case:** No consistent rule is established for K3 when the red cards are split (e.g., Step 4: `["B3","R66","B56","G55","G33","R6"]` → `["G33","B3","R66","B56","G55","R6"]`).  

**Applicability:**  
This skill applies to the observed patterns in H01. Unconfirmed cases (e.g., K2 in Step 5, K3 in Step 4) require further testing to validate or refine the rules.
