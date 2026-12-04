---
name: state-prediction-tk03-h18
description: |
  Skill: Valve Behavior Based on Comparison States
---

### Skill: Valve Behavior Based on Comparison States

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL (A=B):** Apply `[+1, -1, -1, 0]` to tanks A, B, C, D.  
  - **HIGH (A > B):** Apply `[+1, 0, 0, 0]` to tanks A, B, C, D.  
- **V2 (B-C):**  
  - **LOW (B < C):** Apply `[-1, -1, +1, 0]` to tanks A, B, C, D. However, if this would cause B < 0, clamp B to 0.  

**Applicability:**  
- These rules are derived from the trajectory `H18`, where V1 and V2 were opened under specific comparison states.  
- **V3 (C-D)** is untested in this instance and has no observed behavior.  

**Unresolved Cases:**  
- **V1 (A-B):** No observed behavior for **LOW (A < B)**.  
- **V2 (B-C):** No observed behavior for **EQUAL (B=C)** or **HIGH (B > C)**.  
- **V3 (C-D):** No steps involving V3 in the trajectory.  

**Evidence:**  
- Trajectory `H18` confirms the rules for V1 (EQUAL, HIGH) and V2 (LOW).  
- The clamping rule for B in V2’s LOW case is inferred from step 4 (B=0, no further decrease).  

**Untested Possibilities:**  
- Whether V1’s LOW case would apply `[0, +1, +1, 0]` (symmetric to EQUAL).  
- Whether V2’s EQUAL case would apply `[0, 0, 0, 0]` (no change).  
- V3’s behavior under any comparison.  

This skill captures the observed patterns and acknowledges untested scenarios, preserving alternative explanations.
