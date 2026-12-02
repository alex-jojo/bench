---
name: state-prediction-tk07-h10
description: |
  Skill that triggers comparison-based valve adjustments using shared rules for tank level predictions
---

# Valve Effects Based on Comparison States with Shared Adjustment Rules

## Purpose
Triggers comparison-based valve adjustments by delegating to standardized adjustment rules for V1-V3, ensuring consistent behavior across all valves and comparison states.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Identify valve action**: Determine which valve (V1, V2, or V3) is to be opened.  
2. **Compare connected tanks**: Evaluate the comparison state (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.  
3. **Trigger shared adjustment**:  
   ```text
   [reuse skill: valve-adjustment-based-on-comparison | when: valve opened and comparison known | provides: comparison-driven level adjustments]
   ```  
4. **Clamp levels**: Ensure all tank levels are non-negative.  
5. **Return result**: Output the adjusted [A, B, C, D] levels after applying the valve’s comparison-based changes.

## Verification
- Confirm the comparison result matches the valve's connected tanks.  
- Ensure all changes are applied simultaneously through the shared skill.  
- Validate that no tank level is below zero.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.  
- Changes apply to all four tanks, even if not directly connected to the valve.  
- Zero-clamping is mandatory for all tanks.  
- Comparison results must be HIGH, EQUAL, or LOW.

## Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes.
