---
name: state-prediction-tk02-h06
description: |
  Skill: Valve Behavior Based on Tank Comparison
---

### Skill: Valve Behavior Based on Tank Comparison

**Rules:**
- **Valve V1 (A and B):**  
  - If **A < B** (LOW), **A increases by 1**, **B remains unchanged**.  
  - If **A > B** (HIGH), **B increases by 1**, **A remains unchanged**.  
  - If **A = B** (EQUAL), **no change**.  

- **Valve V2 (B and C):**  
  - If **B < C** (LOW), **B increases by 1**, **C remains unchanged**.  
  - If **B > C** (HIGH), **C increases by 1**, **B remains unchanged**.  
  - If **B = C** (EQUAL), **no change**.  

- **Valve V3 (C and D):**  
  - If **C > D** (HIGH), **C increases by 1**, **D remains unchanged**.  
  - If **C < D** (LOW), **D increases by 1**, **C remains unchanged**.  
  - If **C = D** (EQUAL), **no change**.  

**Applicability:**  
These rules are derived from the observed trajectory (H06), where each valve's action aligns with the comparison of its connected tanks. For example, opening **V2** when **B < C** consistently increased **B** by 1, while **C** remained the same. Similarly, **V3** increased **C** by 1 when **C > D**.  

**Unresolved Cases:**  
- **Inconsistencies in Tank Changes:** In step 4 of the trajectory, **D** increased by 1 after opening **V2**, which is not connected to **D**. This suggests a possible error in the data or an untested scenario where non-connected tanks might indirectly interact.  
- **Zero Boundaries:** The rules assume no tank level drops below zero, but the problem states to clamp levels at zero if necessary. This is implicitly handled in the rules but not explicitly tested in the provided data.  

**Evidence:**  
- **Trajectory H06** confirms the rules for **V1**, **V2**, and **V3** in their respective comparison cases.  
- **Untested Possibility:** The rule for **V2** might have exceptions if other tanks (e.g., **D**) are affected indirectly, but this is not observed in the given data.  

**Conclusion:**  
The rules are valid for the recorded conditions, but the evidence does not rule out alternative explanations for anomalies like the unexplained **D** increase in step 4.
