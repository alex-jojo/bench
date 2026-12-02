---
name: state-prediction-tk03-h13
description: |
  Skill: Valve Rule Inference for Tank Level Changes with Shared Adjustment
---

### Skill: Valve Rule Inference for Tank Level Changes with Shared Adjustment

#### Supported Rules
1. **Valve V1 (A and B):**  
   - **EQUAL (A = B):**  
     - **A increases by 1** (e.g., [4,4,6,7] → [5,3,5,7]).  
     - **B decreases by 1**.  
   - **HIGH (A > B):**  
     [reuse skill: valve-comparison-adjustment | when: A > B | provides: A increases, B unchanged]  

2. **Valve V2 (B and C):**  
   - **LOW (B < C):**  
     [reuse skill: valve-comparison-adjustment | when: B < C | provides: B decreases, C increases]  
   - **HIGH (B > C):**  
     - **Unresolved** (no observed cases where B > C in trajectory H13).  

3. **Valve V3 (C and D):**  
   - **EQUAL (C = D):**  
     - **C decreases by 1** (e.g., [6,3,6,7] → [5,4,7,7]).  
     - **D remains unchanged**.  
   - **LOW (C < D):**  
     [reuse skill: valve-comparison-adjustment | when: C < D | provides: C increases, D unchanged]  
   - **HIGH (C > D):**  
     - **Unresolved** (no observed cases where C > D in trajectory H13).  

#### Applicability
- The rules apply **only to the observed comparison cases** in the trajectory H13.  
- **Unresolved cases** (e.g., V1 LOW, V2 HIGH, V3 HIGH) **cannot be inferred** from the given data.  

#### Unresolved Cases
- **V1 (A < B):** No evidence to determine the effect.  
- **V2 (B > C):** No evidence to determine the effect.  
- **V3 (C > D):** No evidence to determine the effect.  

#### Observations
- The trajectory H13 demonstrates that **valve actions depend on the comparison between connected tanks**.  
- **Incorrect valve choices** (e.g., opening V3 repeatedly when C < D) may lead to suboptimal outcomes (e.g., failing to reach the goal).  
- **Budget constraints** (6 steps) may limit the ability to explore all possible valve sequences.  

#### Note
This skill is **limited to the cases covered in the provided trajectory**. Future tasks must account for **untested possibilities** (e.g., C > D, A < B, B > C) and validate rules empirically.
