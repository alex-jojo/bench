---
name: state-prediction-tk11-h10
description: |
  Skill: Valve Change Rules Based on Comparison Cases with Reuse
---

### Skill: Valve Change Rules Based on Comparison Cases  

**Supported Rules:**  
1. **Valve V1:**  
   - **EQUAL (A = B):** [reuse skill: valve-delta-rules | when: V1 EQUAL | provides: delta vector [-1, +1, 0, 0]]  
   - **LOW (A < B):** [reuse skill: valve-delta-rules | when: V1 LOW | provides: delta vector [1, -1, 0, 1]]  
   - **HIGH (A > B):** [reuse skill: valve-delta-rules | when: V1 HIGH | provides: delta vector [0, +1, 0, 0]]  

2. **Valve V2:**  
   - **LOW (B < C):** [reuse skill: valve-delta-rules | when: V2 LOW | provides: delta vector [0, -1, 0, 1]]  
   - **HIGH (B > C):** [reuse skill: valve-delta-rules | when: V2 HIGH | provides: delta vector [0, 0, 0, -1]]  
   - **EQUAL (B = C):** [reuse skill: valve-delta-rules | when: V2 EQUAL | provides: delta vector [+1, -1, 0, 1]]  

3. **Valve V3:**  
   - **HIGH (C > D):** [reuse skill: valve-delta-rules | when: V3 HIGH | provides: delta vector [0, -1, -1, 0]]  
   - **LOW (C < D):** [reuse skill: valve-delta-rules | when: V3 LOW | provides: delta vector [0, +1, 0, 0]]  
   - **EQUAL (C = D):** [reuse skill: valve-delta-rules | when: V3 EQUAL | provides: delta vector [0, -1, +1, -1]]  

**Observations:**  
- The trajectory confirms specific change vectors for certain comparison cases but does not test all combinations.  
- For example, V1's **HIGH (A > B)** and V2's **HIGH/LOW/EQUAL** cases remain untested.  
- The change vectors apply simultaneously to all four tanks, even if the valve is only connected to two.  

**Unresolved Cases:**  
- No evidence exists for valves being opened in **EQUAL** or **LOW** states for V2 or V3, or **HIGH** states for V1.  
- The rules are consistent with the given steps but cannot generalize to untested scenarios.  

**Citation:**  
Trajectory ID: `H10` (steps 1–4).
