---
name: tank-comparison-adjustment
description: |
  Applies level changes to tanks based on pairwise comparisons when a valve is opened. Handles the core mechanism for determining HIGH/EQUAL/LOW comparisons and applying simultaneous adjustments.
---

# Tank Comparison Adjustment Logic

## Purpose
Applies level changes to tanks based on their pairwise comparison (HIGH, EQUAL, LOW) when a valve is opened. This is the core mechanism shared across all valve effect skills.

## When to Use
- When a valve opens and the comparison between its connected tanks is determined.
- When the specific valve's adjustment rules are defined in a higher-level skill.

## Inputs / Expected Context
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).
- The comparison result (HIGH, EQUAL, LOW) between the tanks.
- Valve-specific adjustment rules (e.g., which tanks change and by how much).

## Workflow
1. **Compare Tanks**: Determine if the left tank's level is HIGH (>), EQUAL (=), or LOW (<) compared to the right tank.
2. **Apply Adjustment**: 
   - For **HIGH**: Apply the valve's rule for when the left tank is higher.
   - For **EQUAL**: Apply the valve's rule for equal levels.
   - For **LOW**: Apply the valve's rule for when the left tank is lower.
3. **Simultaneous Changes**: Adjust all affected tanks' levels simultaneously.
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

## Verification
- Check that all changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.

[reuse skill: tank-comparison-adjustment | when: valve comparison adjustment | provides: tank level modification based on comparison]
