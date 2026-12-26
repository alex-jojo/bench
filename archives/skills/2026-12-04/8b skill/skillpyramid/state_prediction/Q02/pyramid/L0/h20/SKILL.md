---
name: state-prediction-q02-h20
description: |
  Provisional Skill: Card Rearrangement Rules for Keys K1, K2, and K3
---

### Provisional Skill: Card Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **K1 (Blue)**  
   - **BOTH_RIGHT**: Move both Blue cards to the left half, shifting each left by one position.  
     - Example: In step 2 (before: positions 5,6; after: positions 4,5).  
     - Example: Step 3 (before: positions 4,5; after: positions 3,4).  
   - **SPLIT**: Move the left Blue card to the front.  
     - Example: Step 5 (before: positions 1,3; after: position 1 remains, but other cards shift).  

2. **K2 (Green)**  
   - **BOTH_LEFT or BOTH_RIGHT**: Move both Green cards to the front of the queue.  
     - Example: Step 1 (BOTH_LEFT: positions 1,3 → front).  
     - Example: Step 6 (BOTH_RIGHT: positions 4,5 → front).  
   - **SPLIT**: Swap the positions of the two Green cards.  
     - Example: Step 7 (positions 1,5 → swapped to positions 1 and 5).  

3. **K3 (Red)**  
   - **BOTH_RIGHT**: No clear pattern observed in this trajectory. The Red cards remained in the right half, but other cards shifted. Further evidence is needed.  

#### **Unresolved Cases**
- **K3 (Red)**: The effect of pressing K3 is ambiguous in this instance. The only observed case (step 4) did not involve a clear rearrangement rule.  
- **SPLIT for K1**: The rule for SPLIT in K1 is inferred from step 5, but no other SPLIT cases are present to confirm consistency.  

#### **Applicability**
- Rules apply only to the observed cases in this trajectory.  
- **K1 and K2** rules are consistent with their respective cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- **K3** requires further testing to determine its behavior.  

#### **Evidence**
- Trajectory **H20** (steps 1–8) and the terminal reward of **0** confirm the rules for K1 and K2, while K3’s behavior remains untested.  
- No contradictions in the observed steps for K1 and K2.  

This skill is provisional and must be validated with additional data for K3 and other cases.
