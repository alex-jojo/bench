---
name: state-prediction-tk01-h19
description: |
  Skill: Valve Effect Rules from Trajectory H19 with Reused Comparison Adjustment
---

### Skill: Valve Effect Rules from Trajectory H19

**Supported Rules**  
- **V1 (A and B):**  
  - [reuse skill: valve-comparison-adjustment | when: V1 opens | provides: level adjustment based on A and B comparison]  

- **V2 (B and C):**  
  - [reuse skill: valve-comparison-adjustment | when: V2 opens | provides: level adjustment based on B and C comparison]  

- **V3 (C and D):**  
  - [reuse skill: valve-comparison-adjustment | when: V3 opens | provides: level adjustment based on C and D comparison]  

**When to Use**  
This skill applies to all valve actions in trajectory H19, delegating adjustment logic to the `valve-comparison-adjustment` skill for standardized comparisons.

**Inputs / Expected Context**  
- Current levels of tanks A, B, C, D.  
- Specified valve action (V1, V2, or V3).  

**Workflow**  
1. Identify the valve action (V1, V2, or V3) and its connected tanks (A-B, B-C, or C-D).  
2. Trigger the `valve-comparison-adjustment` skill with the relevant tank pair.  
3. Apply simultaneous adjustments to the connected tanks based on their comparison (LOW, EQUAL, HIGH).  
4. Clamp all tank levels to ensure no value drops below zero.  

**Verification**  
- Confirm adjustments align with `valve-comparison-adjustment` rules.  
- Ensure all tank levels remain non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve opens; others remain inactive.  
- Adjustments apply simultaneously to connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for all four tanks after the valve's adjustment.
