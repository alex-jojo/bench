---
name: state-prediction-tk05-h04
description: |
  Skill: Valve Effect Rules Based on Comparison with Reuse
---

### Skill: Valve Effect Rules Based on Comparison with Reuse

**Rules for Valve Actions:**

1. **Valve V1 (A and B):**  
   - Triggers tank-comparison-adjustment with comparison logic for A vs B.  
2. **Valve V2 (B and C):**  
   - Triggers tank-comparison-adjustment with comparison logic for B vs C.  
3. **Valve V3 (C and D):**  
   - Triggers tank-comparison-adjustment with comparison logic for C vs D.  

[reuse skill: tank-comparison-adjustment | when: valve opens and comparison is determined | provides: level adjustments based on comparison and valve rules]

**Applicability and Notes:**  
- This skill delegates all adjustment logic to tank-comparison-adjustment, which handles the core mechanism of determining HIGH/EQUAL/LOW comparisons and applying simultaneous adjustments.  
- Valve-specific rules (e.g., which tanks change and by how much) are defined in the shared skill.  
- All changes are applied simultaneously, and tanks cannot go below 0.  

**Example Trajectory (H04):**  
- The trajectory demonstrates consistent application of the shared adjustment logic, achieving the goal with a budget of 8 steps.
