---
name: state-prediction-tk07-h10
description: |
  Skill: Valve Rule Inference from Trajectory H10 with delta application delegation
---

### Skill: Valve Rule Inference from Trajectory H10

**Supported Rules:**  
- **Valve V1 (A and B):**  
  - **Comparison HIGH (A > B):**  
    - ΔA = 0, ΔB = -1, ΔC = +1, ΔD = 0  
  - **Comparison LOW (A < B):**  
    - ΔA = 0, ΔB = +1, ΔC = -1, ΔD = 0  

- **Valve V3 (C and D):**  
  - **Comparison LOW (C < D):**  
    - ΔA = 0, ΔB = -1, ΔC = 0, ΔD = 0  
  - **Comparison EQUAL (C = D):**  
    - ΔA = 0, ΔB = +1, ΔC = +1, ΔD = 0  
  - **Comparison HIGH (C > D):**  
    - ΔA = +1, ΔB = -1, ΔC = +1, ΔD = 0  

**Unresolved Cases:**  
- **Valve V2 (B and C):**  
  - No explicit steps in H10 to infer rules.  

**Observations:**  
- **Trajectory H10** confirms that V3's effect on B depends on the comparison between C and D.  
- **V1** adjusts B and C based on A-B comparison.  
- **V3** also affects A in HIGH comparison, suggesting non-local rules.  

**Evidence Rules Out:**  
- **Valve V3 cannot directly affect A** unless via an unobserved mechanism.  
- **Valve V2** rules remain unverified due to lack of data.  

**Conclusion:**  
The trajectory establishes V1 and V3 rules for specific comparisons, but V2 and edge cases remain untested. Skill applies to V1 and V3 under observed conditions.

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]
