---
name: state-prediction-tk11-h09
description: |
  Skill: Valve Delta Rules for Comparison Cases (reuses valve-delta-rules)
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**  
[reuse skill: valve-delta-rules | when: valve and comparison case identified | provides: delta vector for all four tanks]

**Unresolved Cases:**  
- **Valve V2's EQUAL/HIGH cases:** No trajectory steps involve these comparisons.  
- **Valve V1:** Not used in the provided trajectory.  

**Observations:**  
- The delta vectors apply to all four tanks, even if not controlled by the valve.  
- Tank levels are clamped to 0 if negative.  
- The trajectory achieves the goal by alternating V2 and V3, leveraging their delta patterns to increment D (goal) while reducing B (initial).  

**Example:**  
In step 8, V2 opens with B=0 < C=5 (LOW), applying Δ [0, -1, 0, +1]. B remains 0 (clamped), D increases to 8, matching the goal.  

**Conclusion:**  
Rules for V2 (LOW) and V3 (EQUAL/HIGH/LOW) are validated. Other cases remain untested.
