---
name: state-prediction-tk12-h10
description: |
  Skill: Valve Effects Based on Comparison with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Comparison  
**Applicability:** This skill applies to the specific valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) as defined in the problem.  

**Supported Rules:**  
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     [reuse skill: adjust-left-tank-by-comparison | when: A > B | provides: left tank adjustment]  
     - A decreases by 1.  
     - C increases by 1.  
     - D decreases by 1.  
   - **LOW (A < B):** *Untested.*  
   - **EQUAL (A = B):** *Untested.*  

2. **V2 (B-C):**  
   - **HIGH (B > C):**  
     [reuse skill: adjust-left-tank-by-comparison | when: B > C | provides: left tank adjustment]  
     - B decreases by 1.  
     - A increases by 1.  
     - D decreases by 1.  
   - **LOW (B < C):** *Untested.*  
   - **EQUAL (B = C):** *Untested.*  

3. **V3 (C-D):**  
   - **LOW (C < D):**  
     [reuse skill: adjust-left-tank-by-comparison | when: C < D | provides: left tank adjustment]  
     - C decreases by 1.  
     - A increases by 1.  
     - B increases by 1.  
   - **HIGH (C > D):** *Untested.*  
   - **EQUAL (C = D):** *Untested.*  

**Observations from Trajectory H10:**  
- The rules for **HIGH in V1**, **HIGH in V2**, and **LOW in V3** are validated by the provided steps.  
- **Unresolved Cases:**  
  - **LOW in V1** and **HIGH in V3** are not tested in this instance.  
  - **EQUAL comparisons** for all valves remain untested.  
- **Note:** The trajectory successfully reaches the goal, but individual steps (e.g., changes to tanks not directly connected to the opened valve) suggest additional rules may apply, though they are not explicitly defined in the problem context.  

**Unresolved Possibilities:**  
- The behavior for **EQUAL comparisons** or **LOW/HIGH in untested valves** could vary.  
- The observed changes to non-connected tanks (e.g., A and D in V3 steps) may follow a hidden pattern not yet inferred.  

**Citation:** Trajectory H10 provides evidence for the HIGH cases of V1 and V2, and the LOW case of V3.
