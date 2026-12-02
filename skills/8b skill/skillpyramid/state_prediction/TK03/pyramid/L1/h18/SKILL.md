---
name: state-prediction-tk03-h18
description: |
  Skill for Valve Effects and Comparison Rules with delegated deterministic adjustments
---

### Skill for Valve Effects and Comparison Rules with Delegated Adjustments

**Supported Rules:**  
- **Valve V1 (A and B):**  
  - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A+1 B]  
  - **EQUAL (A == B):** A increases by 1, B decreases by 1 (special case handling)  
  - **LOW (A < B):** B increases by 1, A remains unchanged  

- **Valve V2 (B and C):**  
  - **LOW (B < C):** [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B-1 C+1]  
  - **EQUAL (B == C):** B decreases by 1, C decreases by 1 (special case handling)  
  - **HIGH (B > C):** B increases by 1, C decreases by 1  

**Unresolved Cases:**  
- **Valve V2 (EQUAL):** B decreases by 1, C decreases by 1 (special case handling)  
- **Non-connected Tank Effects:** In some steps (e.g., opening V1 affects C), the example shows changes to tanks not directly connected to the valve. This could indicate an error in the example, an unexplained rule, or an interaction between valves not specified in the problem.  

**Observations:**  
- The trajectory H18 demonstrates consistent behavior for V1 and V2, but the effect of V3 and interactions between valves remain untested.  
- The clamping of levels to zero is explicitly applied when a tank's level would drop below zero.  

**Applicability:**  
- These rules apply to the given instance and are derived from the recorded trajectory. They cannot be generalized to other instances without further evidence.  

**Note:** The skill assumes that valve effects are limited to their connected tanks, but the example trajectory contains anomalies (e.g., V1 affecting C) that may require further clarification.
