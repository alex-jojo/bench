---
name: state-prediction-tk01-h10
description: |
  Skill: Valve Rule Inference from Trajectory H10
---

### Skill: Valve Rule Inference from Trajectory H10

**Supported Rules:**
1. **Valve V1**:
   - **EQUAL** (A = B):  
     Δ = [0, +1, 0, 0] (tested in Step 2: A=10, B=10 → B increases by 1).  
   - **LOW** (A < B):  
     Δ = [-1, +1, 0, 0] (tested in Step 3: A=10, B=11 → A decreases by 1, B increases by 1).  
   - **HIGH** (A > B): **Unresolved** (no observed case in trajectory).

2. **Valve V2**:
   - **HIGH** (B > C):  
     Δ = [0, +1, 0, 0] (tested in Steps 5 and 6: B=12, C=0 → B increases by 1).  
   - **LOW** (B < C) and **EQUAL** (B = C): **Unresolved** (no observed case in trajectory).

3. **Valve V3**:
   - **EQUAL** (C = D):  
     Δ = [0, 0, 0, +1] (tested in Step 1: C=2, D=2 → D increases by 1).  
   - **LOW** (C < D):  
     Δ = [0, 0, -1, +1] (tested in Step 4: C=1, D=3 → C decreases by 1, D increases by 1).  
   - **HIGH** (C > D): **Unresolved** (no observed case in trajectory).

**Observations:**
- The rules for **EQUAL** and **LOW** cases are validated by trajectory H10.  
- **HIGH** cases for all valves remain untested, as no steps in H10 involve these conditions.  
- The trajectory successfully reaches the goal using these rules, confirming their applicability in the observed scenarios.  

**Unresolved Possibilities:**  
- The behavior of valves in **HIGH** comparison cases (A > B, B > C, C > D) is not determined by this trajectory. Future experiments would be needed to establish these rules.  

**Citation:**  
Trajectory H10 provides evidence for the rules above. The success of the episode (reward=1) validates the correctness of the inferred rules for the observed cases.
