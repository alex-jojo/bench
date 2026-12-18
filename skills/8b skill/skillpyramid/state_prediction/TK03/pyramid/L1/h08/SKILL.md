---
name: state-prediction-tk03-h08
description: |
  Skill: Valve Rule Inference from Trajectory H08 with delta vector reuse
---

### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules**  
- **V1 (A and B):**  
  - **HIGH** (A > B): Trigger `[reuse skill: valve-delta-vector-application | when: V1-HIGH | provides: delta-vector-application]`  
  - *Untested:* LOW (A < B) and EQUAL (A == B).  

- **V2 (B and C):**  
  - **HIGH** (B > C): Trigger `[reuse skill: valve-delta-vector-application | when: V2-HIGH | provides: delta-vector-application]`  
  - *Untested:* LOW (B < C) and EQUAL (B == C).  

- **V3 (C and D):**  
  - **LOW** (C < D): Trigger `[reuse skill: valve-delta-vector-application | when: V3-LOW | provides: delta-vector-application]`  
  - **EQUAL** (C == D): Trigger `[reuse skill: valve-delta-vector-application | when: V3-EQUAL | provides: delta-vector-application]`  
  - *Untested:* HIGH (C > D).  

**Observations**  
- The rules for **V3** (LOW and EQUAL) are validated by steps 1, 2, and 6.  
- **V2** (HIGH) is confirmed by steps 4 and 7.  
- **V1** (HIGH) is validated by steps 3 and 5.  
- Other comparison cases (LOW/EQUAL for V1/V2, HIGH for V3) remain untested.  

**Unresolved Cases**  
- The impact of **LOW/EQUAL** for V1 and V2, and **HIGH** for V3, cannot be inferred from the provided trajectory. These scenarios may require additional data.  

**Evidence Cited**  
- Trajectory H08 steps 1–7 demonstrate the rules for V1 (HIGH), V2 (HIGH), and V3 (LOW/EQUAL).  
- No steps test other comparison cases, leaving their behavior speculative.  

**Note**  
This skill applies only to the observed rules and cannot generalize to untested scenarios.  

[reuse skill: valve-delta-vector-application | when: valve-comparison-case | provides: delta-vector-application]
