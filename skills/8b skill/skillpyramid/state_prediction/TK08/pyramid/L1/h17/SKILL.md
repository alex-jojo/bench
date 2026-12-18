---
name: state-prediction-tk08-h17
description: |
  Skill: Valve Delta Rules from Trajectory H17 with reused delta vectors
---

### Skill: Valve Delta Rules from Trajectory H17

**Supported Rules:**
- **Valve V1 (LOW case, A < B):**  
  [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: [0,-1,0,+1] delta vector]  
  *Applies to all four tanks. A and B are adjusted (A unchanged, B decreases by 1), while D increases by 1. C remains unchanged.*  
  **Evidence:** Step 1 and Step 4 in trajectory H17.

- **Valve V2 (LOW case, B < C):**  
  [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: [0,-1,0,0] delta vector]  
  *Applies to all four tanks. B decreases by 1; others unchanged.*  
  **Evidence:** Step 3 in trajectory H17.

- **Valve V3 (HIGH case, C > D):**  
  [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: [-1,0,0,-1] delta vector]  
  *Applies to all four tanks. A and D decrease by 1; others unchanged.*  
  **Evidence:** Step 2 and Step 5 in trajectory H17.

**Notes:**  
- The delta vectors are now sourced from the canonical `valve-delta-vectors-for-comparison-cases` skill, ensuring consistent behavior across all comparison cases.  
- A single example cannot confirm rules for untested cases.  
- Trajectory H17's reward of 0 indicates the goal was not met, but this does not affect the validity of the observed rules.  

This skill captures the rules derived from the given trajectory and delegates to the canonical `valve-delta-vectors-for-comparison-cases` skill for consistent delta logic across all comparison cases.
