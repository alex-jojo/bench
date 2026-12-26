---
name: state-prediction-q12-h05
description: |
  Skill for Instance Q12
---

### Skill for Instance Q12

**Supported Rules:**
1. **K3 (R) - BOTH_LEFT**: When both red cards are in positions 1–3, pressing K3 swaps positions 1 and 3.  
   - *Evidence*: Trajectory H05 steps 1 and 2.  
   - *Example*:  
     - Before: `["R41", "B61", "R29", ...]` → After: `["R29", "B61", "R41", ...]` (swap 1 ↔ 3).  
     - Before: `["R29", "R41", "B61", ...]` → After: `["B61", "R29", "R41", ...]` (swap 1 ↔ 3).  

2. **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 swaps positions 1 and 5.  
   - *Evidence*: Trajectory H05 steps 3 and 4.  
   - *Example*:  
     - Before: `["B61", ..., "B59", ...]` → After: `["G4", "B61", ..., "B59", ...]` (swap 1 ↔ 5).  
     - Before: `["G4", ..., "B59", ...]` → After: `["B59", "G4", ..., "R41", ...]` (swap 1 ↔ 5).  

**Unresolved Cases:**  
- No evidence for K3 when red cards are in other configurations (BOTH_RIGHT, SPLIT).  
- No evidence for K2 (G) or other key-color interactions.  

**Applicability:**  
- Use K3 to swap positions 1 ↔ 3 only when both R cards are in the left half.  
- Use K1 to swap positions 1 ↔ 5 only when B cards are split.  

**Trajectory Reference:**  
- H05 steps 1–4 demonstrate these rules leading to the goal.
