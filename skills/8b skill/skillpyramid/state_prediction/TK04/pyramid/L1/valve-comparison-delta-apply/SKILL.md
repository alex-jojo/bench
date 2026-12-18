---
name: valve-comparison-delta-apply
description: |
  Abstract skill for deterministic tank level updates based on valve-connected tank comparisons
---

### Skill: Deterministic Valve Comparison Delta Application

**Purpose**  
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

**When to Use**  
- When a valve (V1, V2, or V3) is opened  
- When the comparison case (HIGH, EQUAL, LOW) between its connected tanks is determined  
- When the goal requires deterministic tank level updates based on valve operations  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Valve action (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks  

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**: Compare the left tank (A for V1, B for V2, C for V3) to the right tank (B for V1, C for V2, D for V3).  
3. **Retrieve Delta Vector**: Use the valve's pre-defined delta for the comparison case (e.g., `rules[action][comparison_case]`).  
4. **Apply Deltas**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Levels**: Ensure no tank level drops below zero.  

**Verification**  
- Confirm the delta vector matches the valve's comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels are clamped to zero if negative.  

**Constraints / Guardrails**  
- Delta vectors are fixed per valve and comparison case (defined in lower-level skills).  
- All changes are applied simultaneously to all tanks, even if not directly connected.  
- Unresolved comparison cases (e.g., EQUAL for V2) must be handled with explicit rules.  

**Output**  
- Updated tank levels [A', B', C', D'] after applying the delta vector.
