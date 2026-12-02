---
name: state-prediction-tk03-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following valve effects based on tank comparisons:  

- **V1 (A-B):** When **A > B (HIGH)**, adds **+1 to A** and **0 to B**.  
- **V2 (B-C):** When **B < C (LOW)**, subtracts **-1 from B** and adds **+1 to C**.  
- **V3 (C-D):** When **C > D (HIGH)**, subtracts **-1 from C** and **0 to D**.  

**Rules Supported:**  
- Valve effects are determined by the comparison between its two tanks.  
- Each valve’s impact is fixed for a given comparison (HIGH, EQUAL, LOW).  

**Unresolved Cases:**  
- **EQUAL comparisons** for any valve (e.g., A=B, B=C, C=D) are untested and cannot be inferred from this trajectory.  
- **V3 was opened twice** in the trajectory, which may contradict the problem’s assumption of "exactly once," but the observed effects remain valid for the given steps.  

**Alternative Explanations:**  
- The valve effects could vary for other comparison types (e.g., EQUAL) if additional data were available.  
- The repeated use of V3 in the trajectory might reflect a specific scenario, but the derived rules apply to the observed cases.  

**Trajectory ID:** H05  
**Observations:** Steps 1–4 confirm the valve effects for HIGH comparisons, with no conflicting evidence.
