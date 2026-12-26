---
name: state-prediction-q10-h07
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K2 (BOTH_RIGHT):** When both blue cards are in the right half (positions 4-6), pressing K2 moves the leftmost blue card (position 4) to the front, followed by the original first two cards (positions 1 and 2) shifted right by one. Example: Trajectory H07, Step 1.  
- **K3 (BOTH_LEFT):** When both red cards are in the left half (positions 1-3), pressing K3 moves the first non-red card (e.g., G33) to the front. Example: Trajectory H07, Step 2.  
- **K3 (SPLIT):** When red cards are split (one in left, one in right), pressing K3 moves the rightmost red card to the front. Example: Trajectory H07, Step 3.  

**Unresolved Cases:**
- **K3 (SPLIT):** Inconsistent behavior observed in Steps 4 and 6 (e.g., G55 and B3 moved to front instead of the rightmost red card). No rule is confirmed for all splits.  
- **K1 (BOTH_LEFT/SPLIT):** Limited evidence. K1’s effect when both green cards are in the left (Step 5) or split (Step 7) is unclear.  

**Applicability:**  
Use the supported rules for K2 and K3 when their respective conditions are met. Avoid assuming K1 or K3 rules for untested branches (e.g., K1’s BOTH_LEFT/SPLIT, K3’s split cases beyond Step 3).  

**Cited Trajectory:** H07 (Steps 1–7).
