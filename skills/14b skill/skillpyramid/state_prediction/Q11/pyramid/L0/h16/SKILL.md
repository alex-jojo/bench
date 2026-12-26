---
name: state-prediction-q11-h16
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**

1. **K3 (B) - BOTH_LEFT**:  
   When both blue cards are in positions 1–3, pressing K3 swaps **positions 1 and 4**.  
   - *Evidence*:  
     - Step 1: Initial queue `["G23","B4","B18","R21","R90","G43"]` → After K3: `["R21","B4","B18","G23","R90","G43"]` (positions 1 and 4 swapped).  
     - Step 4: Initial queue `["B4","B18","G23","R21","G43","R90"]` → After K3: `["R21","B18","G23","B4","G43","R90"]` (positions 1 and 4 swapped).  

2. **K2 (G) - SPLIT**:  
   When green cards are split (one in 1–3, one in 4–6), pressing K2 swaps **positions 4 and 6**.  
   - *Evidence*:  
     - Step 2: Initial queue `["R21","B4","B18","G23","R90","G43"]` → After K2: `["B4","B18","G23","R90","G43","R21"]` (positions 4 and 6 swapped).  
     - Step 3: Initial queue `["B4","B18","G23","R90","G43","R21"]` → After K2: `["B4","B18","G23","R21","G43","R90"]` (positions 4 and 6 swapped).  

**Unresolved Cases:**  
- **K2 (G) - BOTH_LEFT/BOTH_RIGHT**: No observed instances of G cards being both in 1–3 or both in 4–6.  
- **K1 (R)**: No actions involving K1 in this trajectory.  

**Note**: These rules apply only to the observed cases. Other scenarios (e.g., K2 with G in BOTH_LEFT or K1 actions) remain untested and require further data.
