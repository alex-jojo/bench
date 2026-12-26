---
name: state-prediction-tk01-h05
description: |
  Skill: Valve Effect Rules for Tank Level Adjustments with Reuse
---

## Skill: Valve Effect Rules for Tank Level Adjustments with Reuse

### Supported Rules
1. **Valve V1 (A-B):**  
   [reuse skill: valve-comparison-adjustment | when: V1 is opened | provides: standardized comparison-based adjustments]

2. **Valve V2 (B-C):**  
   [reuse skill: valve-comparison-adjustment | when: V2 is opened | provides: standardized comparison-based adjustments]

3. **Valve V3 (C-D):**  
   [reuse skill: valve-comparison-adjustment | when: V3 is opened | provides: standardized comparison-based adjustments]

### Applicability
- These rules apply to all steps in the trajectory where the valve is opened. The changes occur simultaneously for the connected tanks, and levels are clamped at zero if negative.

### Unresolved Cases
- **Step H05-5:** Opening **V3** when **C=10, D=3 (HIGH)** resulted in **A=7** (increase by 1), which is not part of V3's assigned tanks (C-D). This suggests an untested scenario where other tanks might be indirectly affected, or a possible error in the trajectory's recorded state. No evidence rules out this anomaly, as it could represent an unobserved interaction or data inconsistency.
