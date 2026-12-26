---
name: state-prediction-tk03-h20
description: |
  Skill: Valve Behavior Inference from Trajectory H20
---

### Skill: Valve Behavior Inference from Trajectory H20

**Observed Rules:**
- **V3 in EQUAL case (C=D):**  
  - **C decreases by 1** (confirmed in steps 1, 3, and 5).  
  - **A decreases by 1** *only if A > 0* (step 1: A=2→1; step 3: A=0→0).  
  - **D remains unchanged** (steps 1, 3, 5).  
  - **B remains unchanged** (steps 1, 3).  

- **V3 in LOW case (C < D):**  
  - **C increases by 1** (step 2: C=5→6).  
  - **B increases by 1** (step 2: B=8→9).  
  - **D remains unchanged** (step 2: D=6→6).  
  - **A decreases by 1** (step 2: A=1→0).  

- **V1 in LOW case (A < B):**  
  - **B increases by 1** (steps 4 and 6: B=9→10, B=10→11).  
  - **D decreases by 1** *only if D > 0* (step 4: D=6→5; step 6: D=4→4).  
  - **A remains unchanged** (steps 4 and 6).  
  - **C remains unchanged** (steps 4 and 6).  

**Unresolved Cases:**  
- **V3 EQUAL case:** Inconsistent A behavior (step 1: A-1, step 3: A-0). This may indicate a rule where A decreases by 1 unless it is already 0, but this is not definitively confirmed.  
- **V3 LOW case:** Step 5 shows no change (delta [0,0,0,0]), conflicting with step 2’s [−1,+1,+1,0]. This may suggest a rule-dependent on other factors (e.g., tank levels), but the evidence is insufficient to confirm.  
- **V1 LOW case:** Step 6 shows D unchanged (D=4→4), conflicting with step 4’s D-1. This may reflect clamping (D=4 cannot decrease further), but the rule is not fully established.  

**Supported Rules:**  
- **V3 EQUAL:** C−1, A−1 (if >0), B=0, D=0.  
- **V3 LOW:** C+1, B+1, A−1, D=0.  
- **V1 LOW:** B+1, A=0, C=0, D−1 (if >0).  

**Cited Trajectory IDs:**  
- **H20** (steps 1–8).  

**Conclusion:**  
The observed data supports rules for V3 and V1 in specific comparison cases, but inconsistencies in A and D behavior suggest the need for further evidence to confirm fixed delta vectors. Current rules apply to the observed steps but may require refinement.
