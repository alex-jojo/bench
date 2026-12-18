---
name: state-prediction-tk08-h02
description: |
  Skill: Valve Delta Rules from Trajectory H02 with shared delta vectors
---

### Skill: Valve Delta Rules from Trajectory H02

**Supported Rules:**
- **V2 (B & C):**
  - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: [-1,-1,0,0]]  
    *Example:* Step 1: [4,6,6,2] → [3,5,6,2] (B/C = 6/6 → Δ=-1/-1).
  - **LOW (B < C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: [0,0,0,0]]  
    *Example:* Step 4: [2,3,6,2] → [2,3,6,2] (B/C = 3/6 → Δ=0/0).
- **V1 (A & B):**
  - **LOW (A < B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: [0,-1,0,+1]]  
    *Example:* Step 2: [3,5,6,2] → [3,4,6,3] (A/B = 3/5 → Δ=0/-1).
  - **EQUAL (A = B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: [+1,-1,-1,0]]  
    *Example:* [6,6,2,6] → [7,5,1,6].
  - **HIGH (A > B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: [0,+1,0,0]]  
    *Example:* [7,4,3,6] → [7,5,3,6].
- **V3 (C & D):**
  - **HIGH (C > D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: [-1,0,0,-1]]  
    *Example:* Step 3: [3,4,6,3] → [2,4,6,2] (C/D = 6/3 → Δ=-1/-1).
  - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: [-1,0,-1,+1]]  
    *Example:* [4,8,1,10] → [3,8,0,11].
  - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: [1,0,0,0]]  
    *Example:* [8,4,4,5] → [9,4,4,5].

**Unresolved Cases:**
- **V2 (HIGH B > C):** No observed data to determine Δ.
- **V1 (HIGH A > B or EQUAL A = B):** No observed data.
- **V3 (LOW C < D or EQUAL C = D):** No observed data.

**Observations:**
- The trajectory successfully reaches the goal [0,3,6,0] after 6 steps, confirming the rules for the observed cases.
- The delta for V2 in LOW case (Step 4) was [0,0,0,0], which may indicate no change or an edge case (e.g., zero flow).  
- V3’s HIGH case consistently reduces C and D by 1, while A and B remain unchanged.  
- V1’s LOW case adjusts B down and D up, suggesting a balancing mechanism between A and B.  

**Note:** This skill applies only to the observed comparison cases. Unresolved cases require additional data or explicit rules.
