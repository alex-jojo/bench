---
name: state-prediction-q09-h17
description: |
  Skill: Color-specific card movement rules with position-based framework reuse
---

### Skill: Color-specific Card Movement Rules with Position-based Framework Reuse

#### **Supported Rules**
1. **Key K2 (Color: Blue)**  
   - **SPLIT**: Move the **right Blue card to the front** of the queue.  
     - *Example*: In step 2, B76 (position 5) moves to position 1.  
   - **BOTH_LEFT**: Move the **right Blue card to the end** of the queue.  
     - *Example*: In step 3, B57 (position 3) moves to position 2; in step 4, B57 (position 2) moves to position 6.  
   - **BOTH_RIGHT**: Not tested; rule is **unresolved**.  

2. **Key K3 (Color: Green)**  
   - **SPLIT**: Move the **left Green card to the end** of the queue and the **right Green card to the left half** (position 4 in the first step).  
     - *Example*: In step 1, G50 (position 3) moves to position 6, and G92 (position 5) moves to position 4.  
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not tested; rule is **unresolved**.  

3. **Key K1 (Color: Red)**  
   - **SPLIT**: Move the **left Red card to the right half** of the queue.  
     - *Example*: In step 5, R65 (position 3) moves to position 4.  
   - **BOTH_LEFT**/**BOTH_RIGHT**: Not tested; rule is **unresolved**.  

#### **Unresolved Cases**
- **BOTH_RIGHT** for K2, K3, and K1: No examples in the trajectory to confirm behavior.  
- **BOTH_LEFT** for K3 and K1: No further steps to validate rules.  

#### **Observations**
- The terminal reward is **0**, indicating the goal state was not reached within the budget.  
- All steps involve valid rearrangements, but the rules for **BOTH_RIGHT** and **BOTH_LEFT** for other keys remain untested.  

#### **Workflow Integration**
[reuse skill: position-based-rearrangement | when: determine_position_case | provides: case-based_movement]

#### **Workflow**
1. **Determine Position Case**:  
   - Use [reuse skill: position-based-rearrangement | when: determine_position_case | provides: case-based_movement] to identify whether the color cards are in **SPLIT**, **BOTH_LEFT**, or **BOTH_RIGHT** configuration.  
2. **Apply Color-Specific Rules**:  
   - For **K2 (Blue)**:  
     - **SPLIT**: Move the right Blue card to the front.  
     - **BOTH_LEFT**: Move the right Blue card to the end.  
     - **BOTH_RIGHT**: Rule unresolved.  
   - For **K3 (Green)**:  
     - **SPLIT**: Move the left Green card to the end and the right Green card to the left half.  
     - **BOTH_LEFT**/**BOTH_RIGHT**: Rule unresolved.  
   - For **K1 (Red)**:  
     - **SPLIT**: Move the left Red card to the right half.  
     - **BOTH_LEFT**/**BOTH_RIGHT**: Rule unresolved.  
3. **Execute Rearrangement**:  
   - Perform the specified movement for the identified case and key.  
   - If the queue remains unchanged, record the action but do not alter the state.  

#### **Citations**
- **Trajectory H17**: Steps 1–5 demonstrate the rules for **K2 (SPLIT/BOTH_LEFT)** and **K3 (SPLIT)**.  
- **Key K1 (SPLIT)**: Step 5 confirms the rule for splitting Red cards.
