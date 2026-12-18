---
name: state-prediction-q09-h11
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 Based on Trajectory H11 with Position-based Reuse
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 Based on Trajectory H11

#### **Supported Rules**
1. **K1 (Red)**  
   - **Split Case:**  
     [reuse skill: position-based-rearrangement | when: split case | provides: position-based movement]  
   - **Both_Left Case:**  
     [reuse skill: position-based-rearrangement | when: both-left case | provides: position-based movement]  
   - **Both_Right Case:**  
     [reuse skill: position-based-rearrangement | when: both-right case | provides: position-based movement]  

2. **K2 (Blue)**  
   - **Split Case:**  
     [reuse skill: position-based-rearrangement | when: split case | provides: position-based movement]  
   - **Both_Left Case:**  
     [reuse skill: position-based-rearrangement | when: both-left case | provides: position-based movement]  
   - **Both_Right Case:**  
     [reuse skill: position-based-rearrangement | when: both-right case | provides: position-based movement]  

3. **K3 (Green)**  
   - **Split Case:**  
     [reuse skill: position-based-rearrangement | when: split case | provides: position-based movement]  
   - **Both_Left Case:**  
     [reuse skill: position-based-rearrangement | when: both-left case | provides: position-based movement]  
   - **Both_Right Case:**  
     [reuse skill: position-based-rearrangement | when: both-right case | provides: position-based movement]  

#### **Unresolved Cases**
- **Both_Left/Both_Right for K1 and K3:**  
  No explicit examples in the trajectory to confirm rules for these cases. Hypotheses are based on inferred patterns from other keys.  
- **Both_Right for K2:**  
  No example provided; rules are speculative.  

#### **Observations**
- The trajectory confirms **split-case rules** for all keys.  
- **K2** demonstrates distinct behavior in **both_left** (moving right card to right half) and **split** (moving right card to left half).  
- **K1** and **K3** share similar split-case rules but differ in how they handle the right card (K1: stays; K3: moves to end of right half).  

#### **Citations**
- **Trajectory H11** (steps 1–5) provides direct evidence for split-case rules.  
- **Step 4** (K2, both_left) confirms moving the right card to the right half.
