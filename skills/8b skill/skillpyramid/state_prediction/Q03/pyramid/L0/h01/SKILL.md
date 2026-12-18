---
name: state-prediction-q03-h01
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **Key K1 (G)**  
   - **SPLIT**: When the two G cards are split (one in the left half [positions 1–3], one in the right half [positions 4–6]), the **left G card moves to position 1**, and the right G card remains in its original position.  
     *Example*: In step 4, G cards were at positions 3 and 6 (split). After pressing K1, G17 (left G) moved to position 1, and G36 (right G) stayed at position 6.

2. **Key K2 (R)**  
   - **BOTH_LEFT**: When both R cards are in the left half (positions 1–3), they **shift right by one position** (positions 2–4).  
     *Example*: In step 1, R cards were at positions 1 and 2 (BOTH_LEFT). After pressing K2, they moved to positions 2 and 3.  
   - **BOTH_RIGHT/SPLIT**: No change.  
     *Example*: In step 2 (R cards at positions 3 and 4, SPLIT) and step 5 (R cards at positions 4 and 5, BOTH_RIGHT), pressing K2 left the queue unchanged.

3. **Key K3 (B)**  
   - **BOTH_RIGHT**: When both B cards are in the right half (positions 4–6), they **shift left by one position** (positions 3–5).  
     *Example*: If B cards were at positions 5 and 6 (BOTH_RIGHT), pressing K3 would move them to positions 4 and 5.  
   - **BOTH_LEFT/SPLIT**: No change.  
     *Example*: In step 3 (B cards at positions 1 and 2, BOTH_LEFT) and step 7 (B cards at positions 2 and 6, SPLIT), pressing K3 left the queue unchanged.

#### **Unresolved Cases**
- **K1 (G)**: Behavior when both G cards are in the left or right half is untested (no observations in the trajectory).  
- **K2 (R)**: Behavior when both R cards are split (e.g., one in left, one in right) is untested.  
- **K3 (B)**: Behavior when both B cards are split is untested.  

#### **Evidence**
- **Trajectory H01** provides direct observations for the rules above.  
- The terminal reward of **0** indicates the goal was not reached, but the steps confirm the rules for the observed cases.  
- Unresolved cases cannot be inferred from the given data.  

This skill applies to the instance **Q03** and is derived from the public trajectory **H01**.
