---
name: valve-comparison-effects
description: |
  Determines tank level changes based on valve comparisons (LOW/EQUAL/HIGH) with consistent rules for V1-V3. Resolves validated patterns while preserving unresolved cases as open questions.
---

### Skill: Valve Comparison Effects

**Purpose**  
Predicts tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

**When to Use**  
- When a valve opens, compare its assigned tanks (A-B for V1, B-C for V2, C-D for V3).
- Apply the corresponding rule to adjust tank levels simultaneously.

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D].
- Valve action (V1, V2, or V3).
- Comparison result (LOW, EQUAL, or HIGH).

**Workflow**  
1. **Compare tanks**: Determine if the left tank is less than, equal to, or greater than the right tank.  
2. **Apply rules**:  
   - **V1 (A & B)**:  
     - **LOW (A < B)**: B decreases by 1.  
     - **EQUAL (A = B)**: A increases by 1, B decreases by 1.  
     - **HIGH (A > B)**: B increases by 1.  
   - **V2 (B & C)**:  
     - **LOW (B < C)**: B increases by 1, C decreases by 1.  
     - **EQUAL (B = C)**: No change.  
     - **HIGH (B > C)**: B increases by 1, C decreases by 1.  
   - **V3 (C & D)**:  
     - **LOW (C < D)**: C decreases by 1, D increases by 1.  
     - **EQUAL (C = D)**: No change.  
     - **HIGH (C > D)**: C increases by 1, D decreases by 1.  
3. **Clamp to zero**: If any tank level drops below zero, set it to zero.  

**Verification**  
- Confirm tank levels match expected changes after applying the rule.  
- Ensure clamping to zero is applied for negative values.  

**Constraints / Guardrails**  
- Only one valve opens per action.  
- Tank levels are nonnegative integers.  
- Unresolved cases (e.g., EQUAL for V2, HIGH for V3) are not tested in all scenarios.  

**Output**  
- Updated tank levels [A, B, C, D] after applying the valve's effect.
