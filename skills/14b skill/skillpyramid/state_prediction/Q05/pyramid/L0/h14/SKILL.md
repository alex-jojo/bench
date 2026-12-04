---
name: state-prediction-q05-h14
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**
1. **K1 (B) - Split Case:**  
   When both blue cards are split (one in left half, one in right), pressing **K1** moves the **left blue card to the front (position 1)** and the **right blue card to position (original position - 1)**.  
   - **Evidence:**  
     - Step 3: B71 (pos 3) → pos 2; B43 (pos 6) → pos 5.  
     - Step 4: B71 (pos 2) → pos 1; B43 (pos 5) → pos 4.  
   - **Unconfirmed Case:** Step 1 shows B43 (pos 1) → pos 6 and B71 (pos 4) → pos 3, which may be a special case or anomaly.

2. **K2 (R) - Split Case:**  
   When both red cards are split, pressing **K2** **swaps them**.  
   - **Evidence:** Step 2: R41 (pos 2) ↔ R37 (pos 5).  
   - **Unconfirmed Case:** Step 5 shows no swap of R cards (pos 3 ↔ 6), but unrelated G cards swapped (pos 2 ↔ 5). This may indicate a missing condition or data inconsistency.

**Unresolved Cases:**  
- **K1 (B) - Split Case:** Step 1’s behavior (B43 → pos 6, B71 → pos 3) does not align with the general rule.  
- **K2 (R) - Split Case:** Step 5’s lack of R-swap and G-swap suggests potential interactions with other card positions or unobserved rules.  

**Applicability:**  
- The rules apply when the inspected color is split.  
- **BOTH_LEFT** and **BOTH_RIGHT** cases are untested in this trajectory.  

**Conclusion:**  
Use the observed split rules for K1 and K2, but treat untested scenarios (e.g., K1 with left B in pos 1, K2 with R in different split positions) as unresolved.  

---  
**Trajectory ID:** H14  
**Observations:** Steps 1–7 confirm split-case behavior for K1 (partial) and K2 (partial).
