---
name: state-prediction-q02-h17
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Key Rules Observed:**
- **K1 (B):** When both blue cards are *SPLIT* (one in positions 1–3, one in 4–6), pressing K1 swaps the right blue card to position 1 and the previous first card to position 2.  
  - Example: Trajectory H17 steps 1 and 3.  

- **K3 (R):** When both red cards are *SPLIT* (one in positions 1–3, one in 4–6), pressing K3 swaps the left red card to position 1 and the previous first card to position 4.  
  - Example: Trajectory H17 steps 2 and 4.  

- **K2 (G):**  
  - If both green cards are *SPLIT* (e.g., positions 4 and 6), pressing K2 swaps the left green card to position 1 and the card in position 5 to position 2.  
  - If both green cards are *BOTH_RIGHT* (positions 5 and 6), pressing K2 swaps the left green card (position 5) to position 1, leaving the right green card (position 6) unchanged.  
  - Example: Trajectory H17 steps 5 and 7.  

**Unresolved Cases:**  
- No observations test K1 or K3 when their target colors are *BOTH_LEFT* or *BOTH_RIGHT*.  
- No observations test K2 when green cards are *BOTH_LEFT*.  

**Applicability:**  
These rules apply to the observed cases in trajectory H17. Other scenarios (e.g., K2 with *BOTH_LEFT* green cards) remain untested and require further data.
