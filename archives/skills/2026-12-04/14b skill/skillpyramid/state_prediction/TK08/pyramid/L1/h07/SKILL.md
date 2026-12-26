---
name: state-prediction-tk08-h07
description: |
  Provisional Skill: Valve Effects Based on Comparison (with shared logic reuse)
---

### Provisional Skill: Valve Effects Based on Comparison

**Observed Rules:**
- **V1 (A vs B):** When comparison state is LOW (A < B), changes are:
  - A: 0
  - B: -1
  - C: 0
  - D: +1  
  *Supported by steps 4 and 6 of trajectory H07.*

- **V2 (B vs C):** When comparison state is HIGH (B > C), changes are:
  - A: -1 (clamped to 0 if A = 0)
  - B: +1
  - C: -1
  - D: 0  
  *Supported by steps 1 and 5 of H07.*

- **V3 (C vs D):** When comparison state is LOW (C < D), changes are:
  - A: -1 (clamped to 0 if A = 0)
  - B: 0
  - C: -1
  - D: +1  
  *Supported by steps 2 and 3 of H07.*

**Unresolved Cases:**
- **Untested Comparison States:**  
  - V1 when A = B (EQUAL) or A > B (HIGH).  
  - V2 when B = C (EQUAL) or B < C (LOW).  
  - V3 when C = D (EQUAL) or C > D (HIGH).  
  *These remain untested in the provided trajectory.*

**Clamping Rule:**  
If any tank level would drop below zero due to the fixed change pattern, it is set to zero (e.g., A = 0 in step 5 for V2). This behavior is implicitly validated by the trajectory (e.g., steps 3 and 5).

**Workflow:**
1. [reuse skill: valve-comparison-logic | when: valve action is requested | provides: comparison state (HIGH/LOW/EQUAL)]
2. For the specified valve, apply the pre-defined change pattern based on the comparison state returned by the reused logic.
3. Clamp any tank level below zero to zero before finalizing results.

**Conclusion:**  
The trajectory confirms fixed change patterns for V1 (LOW), V2 (HIGH), and V3 (LOW). Other valve-comparison combinations require further testing.
