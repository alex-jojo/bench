---
name: state-prediction-tk01-h12
description: |
  Skill: Valve Effects Based on Tank Comparison using standardized adjustment logic
---

**Skill: Valve Effects Based on Tank Comparison**  
When a valve is opened, its effect on the connected tanks is determined by the comparison between the left and right tanks (before the action). The adjustment logic is delegated to a standardized skill for consistency.

**Applicability:**  
- **V1 (A and B):** Observed in steps where A < B (e.g., step 3: A=2 → 1, B=5 → 6).  
- **V2 (B and C):** Observed in steps where B < C (e.g., step 2: B=6 → 5, C=8 → 9).  
- **V3 (C and D):** Observed in steps where C == D (e.g., step 1: D=8 → 9).  

**Unresolved Cases:**  
- **HIGH comparisons** (left > right) are untested in the provided data. While inferred from the pattern of LOW and EQUAL cases, no explicit examples exist to confirm this rule.  

**Workflow:**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Delegate adjustment logic** to [reuse skill: valve-comparison-adjustment | when: comparison result | provides: standardized level adjustments].  
3. **Clamp values** to ensure no tank level drops below zero.  

**Verification:**  
- Confirm adjustments match the comparison type.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails:**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
