---
name: state-prediction-q02-h01
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When both B cards are in positions 1–3 (BOTH_LEFT), swap cards at positions **2** and **5**.  
  *Evidence*: Trajectory H01, step 1: Pressing K1 with B cards in positions 1 and 3 caused G79 (pos 2) and G68 (pos 5) to swap.  
- **K2 (G)**: When G cards are split (one in positions 1–3, one in 4–6), swap cards at positions **3** and **6**.  
  *Evidence*: Trajectory H01, steps 2 and 5: Pressing K2 with G cards in positions 2 & 5 (step 2) and 2 & 6 (step 5) both caused positions 3 and 6 to swap.  
- **K3 (R)**: When R cards are split (one in positions 1–3, one in 4–6), swap cards at positions **4** and **5**.  
  *Evidence*: Trajectory H01, steps 3 and 4: Pressing K3 with R cards in positions 3 & 4 (step 3) and 3 & 6 (step 4) both caused positions 4 and 5 to swap.  

**Unresolved Cases:**  
- No observations for K1 when B cards are in positions 4–6 (BOTH_RIGHT) or split.  
- No observations for K3 when R cards are in positions 4–6 (BOTH_RIGHT) or split.  
- No observations for K2 when G cards are in positions 4–6 (BOTH_RIGHT).  

**Applicability:**  
Apply the above rules when the inspected color's cards are in the specified configuration (BOTH_LEFT/SPLIT). Unobserved configurations remain untested and may have different effects.  

**Trajectory Cited:** H01.
