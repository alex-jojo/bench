---
name: valve-comparison-effect-rules
description: |
  Defines the effects of opening each valve based on the comparison between its connected tanks, including changes to non-connected tanks as observed in the trajectory data.
---

# Valve Comparison Effect Rules

## Purpose
Specifies the tank level changes when a valve opens based on the comparison between its connected tanks (HIGH/LOW/EQUAL). Changes affect both directly connected tanks and potentially non-connected tanks as observed in the trajectory data.

## When to Use
- When a valve (V1, V2, or V3) is opened, and the comparison between its connected tanks is HIGH, LOW, or EQUAL.
- When tank levels must be clamped to zero if negative after changes.

## Inputs / Expected Context
- Current tank levels [A, B, C, D] before valve operation.
- The valve to open (V1, V2, or V3).
- The comparison result between the valve's connected tanks (HIGH, LOW, or EQUAL).

## Workflow
1. **Valve V1 (A & B):**
   - **LOW (A < B):**  
     - B decreases by 1.  
     - C decreases by 1.  
   - **HIGH (A > B):**  
     - A decreases by 1.  
     - C increases by 1.  
     - D increases by 1.  
   - **EQUAL (A == B):**  
     - No change.  

2. **Valve V2 (B & C):**
   - **LOW (B < C):**  
     - D increases by 1.  
   - **HIGH (B > C):**  
     - B increases by 1.  
     - C decreases by 1.  
   - **EQUAL (B == C):**  
     - No change.  

3. **Valve V3 (C & D):**
   - **LOW (C < D):**  
     - D increases by 1.  
   - **HIGH (C > D):**  
     - C increases by 1.  
   - **EQUAL (C == D):**  
     - No change.  

4. **Apply changes simultaneously to all affected tanks.**  
5. **Clamp all tank levels to zero if negative.**

## Verification
- Confirm tank levels match expected changes after applying the rules.  
- Ensure non-connected tanks (e.g., D for V2) are updated as observed in the trajectory data.  
- Validate that clamping to zero occurs for negative levels.

## Constraints / Guardrails
- Only the specified valve opens; others remain inactive.  
- Changes apply simultaneously to all affected tanks.  
- Tank levels cannot go below zero.  
- Rules are based on observed trajectories and may not generalize to untested comparisons.  

## Output
- Updated tank levels [A, B, C, D] after applying the valve's effect based on the comparison.
