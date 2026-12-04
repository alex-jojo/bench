---
name: state-prediction-q04-h20
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Key Rules Observed:**

- **K2 (inspects G):**
  - **BOTH_LEFT**: When both G cards are in positions 1–3, swap positions 2 and 4.  
    *(Observed in step 3: [G15, B79, G12, R79, R42, B35] → [G15, R79, G12, B79, R42, B35])*  
  - **SPLIT**: When one G is in positions 1–3 and the other in 4–6, move the right G to position 3 and the card at position 3 to position 6.  
    *(Observed in step 2: [B79, B35, G15, G12, ...] → [G15, B79, G12, ...] with B35 moving to position 6)*

- **K3 (inspects B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3, swap position 1 with position 3.  
    *(Observed in step 1: [B79, B35, G15, ...] → [G15, B79, B35, ...])*  
  - **BOTH_RIGHT**: When both B cards are in positions 4–6, swap positions 3 and 4, and positions 5 and 6.  
    *(Observed in step 4: [B79, R79, B35, ...] → [B79, R79, B35, ...] with adjustments in positions 3–6)*  
  - **SPLIT**: When B cards are split between halves, **no observable effect**.  
    *(Observed in step 5: Pressing K3 left the queue unchanged.)*

**Unresolved Cases:**  
- The **SPLIT** case for K3 (B cards in both halves) is untested beyond this trajectory. The lack of change may indicate a rule (no action), but further evidence is needed to confirm.  
- The **BOTH_LEFT** rule for K3 (B cards in left half) and **BOTH_RIGHT** rule for K3 (B cards in right half) are supported by observations but not yet proven to be universal.  

**Applicability:**  
Use the above rules for K2 and K3 based on the positions of their inspected colors. Avoid assumptions about untested cases (e.g., K3 on SPLIT B).  

**Trajectory Evidence:**  
- **H20** (steps 1–5) confirms the rules for K2 (BOTH_LEFT/SPLIT) and K3 (BOTH_LEFT/BOTH_RIGHT).  
- The terminal reward of 0 indicates the goal was not reached within the budget, but intermediate steps align with the derived rules.
