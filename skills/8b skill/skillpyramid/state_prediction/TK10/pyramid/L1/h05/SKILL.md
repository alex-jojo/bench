---
name: state-prediction-tk10-h05
description: |
  Skill: Valve Action Rules Based on Tank Comparisons with Reuse of Tank Comparison Adjustment Logic
---

### Skill: Valve Action Rules Based on Tank Comparisons with Reuse of Tank Comparison Adjustment Logic

**Supported Rules:**  
1. **V1 (A & B):**  
   - [reuse skill: tank-comparison-adjustment | when: V1 | provides: Adjust based on comparison]  
2. **V2 (B & C):**  
   - [reuse skill: tank-comparison-adjustment | when: V2 | provides: Adjust based on comparison]  
3. **V3 (C & D):**  
   - [reuse skill: tank-comparison-adjustment | when: V3 | provides: Adjust based on comparison]  

**Applicability:**  
- Rules apply only when the specified valve is opened.  
- The `tank-comparison-adjustment` skill determines comparisons (HIGH/EQUAL/LOW) and applies valve-specific adjustments.  
- All changes are applied **simultaneously**, and levels below zero are clamped to zero.  

**Unresolved Cases:**  
- **V2 EQUAL/LOW** and **V3 HIGH/EQUAL** comparisons lack observed examples.  
- **V1 HIGH/LOW** comparisons are untested.  

**Caveats:**  
- A single trajectory cannot establish universal rules (e.g., "V2 always decreases D").  
- Unobserved scenarios may behave differently, requiring further testing.  

**Trajectory Reference:**  
- **H05** demonstrates successful application of the above rules within the budget (4 steps).
