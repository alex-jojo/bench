---
name: state-prediction-tk05-h16
description: |
  Applies valve-specific adjustment rules by reusing shared tank comparison logic
---

# Valve Behavior Rules Based on Tank Comparisons

## Purpose
Applies valve-specific adjustment rules by reusing shared tank comparison logic to determine level changes when valves open.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks need adjustment based on their comparison.
- When specific valve rules (e.g., V1's HIGH case) need to be applied while reusing shared comparison logic.

## Inputs / Expected Context
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).
- The comparison result (HIGH, EQUAL, LOW) between the tanks.
- Valve-specific adjustment rules (e.g., which tanks change and by how much).

## Workflow
1. **Determine Comparison**: Compare the left and right tanks (e.g., A vs B for V1).
2. **Trigger Shared Logic**: 
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opens | provides: tank adjustment based on comparison]
   ```
   Pass the comparison result and valve-specific rules to the shared skill.
3. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.
4. **Clamp to Zero**: If any tank’s level drops below zero, set it to zero.

## Verification
- Confirm that the shared logic correctly applies valve-specific rules based on comparison results.
- Ensure tanks are clamped to zero if levels go negative.
- Validate that only the specified valve’s rules are applied and others remain inactive.

## Constraints / Guardrails
- Only the specified valve’s adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.
- Unresolved cases (e.g., V1’s LOW/EQUAL) are not implemented but preserved as caveats.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
