---
name: state-prediction-q04-h11
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q04 with Reuse of Shared Operation
---

### Skill: Rearrangement Rules for Key Presses in Instance Q04

**Supported Rules:**

1. **K1 (Red):**
   - **BOTH_RIGHT:** When both Red cards are in positions 4–6, the rightmost Red card moves to position 1, and the left Red card remains in its original position.  
     *Example:* Trajectory H11, Step 1: R82 (position 6) → position 1; R18 (position 4) remains at 4.  
   - **SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: SPLIT case for K1 (R) | provides: move right Red card to position 4 in left half]  
     *Example:* Trajectory H11, Step 3: R18 (position 3) and R82 (position 4) → R82 moves to position 4 (left half).  

2. **K2 (Green):**
   - **BOTH_LEFT:** When both Green cards are in positions 1–3, they are moved to positions 3–4 (shifted right by one).  
     *Example:* Trajectory H11, Step 2: G44 (position 2) and G5 (position 3) → positions 3 and 4.  
   - **SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: SPLIT case for K2 (G) | provides: move right Green card to position 3 in left half]  
     *Example:* Trajectory H11, Step 3: G5 (position 3) and G44 (position 4) → G5 moves to position 3 (left half).  

3. **K3 (Blue):**
   - **BOTH_RIGHT:** When both Blue cards are in positions 4–6, they are moved to positions 3–4 (shifted left by one).  
     *Example:* Trajectory H11, Step 4: B34 (position 4) and B65 (position 5) → positions 3 and 4.  
   - **SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: SPLIT case for K3 (B) | provides: move right Blue card to position 4 in left half]  
     *Example:* Trajectory H11, Step 5: B65 (position 4) and B34 (position 5) → B65 moves to position 4 (left half).  

**Observations:**
- The terminal reward (1) confirms the goal state was achieved via the sequence of steps, despite unresolved rules for certain cases.
- Untested possibilities (e.g., SPLIT for K1/K3, BOTH_RIGHT for K2) may exist but are not validated in this instance. Alternative explanations remain viable.
