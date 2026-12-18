---
name: state-prediction-q07-h15
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07 with Reused Card Halves Operation
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

#### **Supported Rules**
1. **K1 (Blue)**  
   - **BOTH_LEFT**: Moves the two blue cards from positions 1–3 to split positions (one in 1–3, one in 4–6).  
     *Example*: Initial positions [1, 3] → After step 3: [2, 4].  
   - **BOTH_RIGHT**: No change (no observed effect).  
     *Example*: Step 5: Both blue cards in positions 5–6 remain unchanged.  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case for K1 | provides: card movement between halves]

2. **K2 (Red)**  
   - **BOTH_LEFT**: Moves the two red cards from positions 1–3 to split positions (one in 1–3, one in 4–6).  
     *Example*: Initial positions [1, 3] → After step 1: [3, 5].  
   - **BOTH_RIGHT**: Moves the two red cards leftward into the left half (positions 1–3).  
     *Example*: Step 4: Initial positions [5, 6] → After step 4: [4, 5]; Step 6: [4, 5] → [3, 4].  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case for K2 | provides: card movement between halves]

3. **K3 (Green)**  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case for K3 | provides: card movement between halves]  
     *Example*: Step 2: Green cards in positions [2, 4] remain unchanged.  
   - **BOTH_LEFT/BOTH_RIGHT**: Untested (not observed in this trajectory).  

#### **Key Observations**
- **K1 and K2** exhibit distinct behavior for **BOTH_LEFT** and **BOTH_RIGHT** cases.  
- **K3** shows no effect when cards are split, but behavior for **BOTH_LEFT/BOTH_RIGHT** is untested.  
- The terminal reward (reward=1) confirms the trajectory achieved the goal, validating the rules applied in steps 1–6.  

#### **Unresolved Cases**
- **K1** and **K3** lack data for **BOTH_RIGHT** and **BOTH_LEFT** cases.  
- **K2**’s **SPLIT** case behavior is untested.  
- **K3**’s **BOTH_LEFT/BOTH_RIGHT** rules are unverified.
