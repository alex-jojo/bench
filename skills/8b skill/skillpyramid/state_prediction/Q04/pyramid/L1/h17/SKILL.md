---
name: state-prediction-q04-h17
description: |
  Provisional Skill for Instance Q04 with SPLIT Case Rearrangement
---

### Provisional Skill for Instance Q04

#### **Supported Rules**
1. **K1 (Red)**  
   - **BOTH_LEFT or BOTH_RIGHT**: No change (unchanged queues).  
     - *Evidence*: In step 5, both R cards were in the right half (positions 4 and 5), and the queue remained unchanged.  
   - **SPLIT**: [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
     - *Evidence*: Step 1: R cards moved from positions 3 (left) and 5 (right) to 4 and 6 (both right).  

2. **K2 (Green)**  
   - **BOTH_LEFT**: No change (unchanged queues).  
     - *Evidence*: Step 2: Both G cards were in the left half (positions 1 and 3), and the queue remained unchanged.  
   - **SPLIT**: [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
     - *Evidence*: Step 4: G cards moved from positions 1 (left) and 4 (right) to 1 (left) and 6 (right).  

3. **K3 (Blue)**  
   - **BOTH_RIGHT**: Swaps the two B cards to a **SPLIT** configuration (one in left, one in right).  
     - *Evidence*: Step 3: B cards moved from positions 4 and 5 (both right) to 3 (left) and 4 (right).  
   - **SPLIT**: [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
     - *Evidence*: Step 4: B cards moved from positions 3 (left) and 4 (right) to 3 (left) and 6 (right).  

#### **Unresolved Cases**
- **K1 (Red)**: When both R cards are in the **SPLIT** configuration, the exact rearrangement rule (e.g., swapping, shifting) is ambiguous.  
- **K3 (Blue)**: When both B cards are in the **SPLIT** configuration, the rule for further movement (e.g., swapping, shifting) is not fully determined.  

#### **Observations**
- The **terminal reward of 0** confirms the trajectory did not reach the goal within the budget.  
- **K1** and **K3** show distinct behavior depending on the initial card positions, while **K2** appears inert for **BOTH_LEFT**.  

#### **Applicability**
- These rules apply to the **specific cases** observed in trajectory H17. Other configurations (e.g., **BOTH_LEFT** for K3) may require further testing.  

#### **Citations**
- **Trajectory H17**: Steps 1–5 provide direct evidence for the rules above.
