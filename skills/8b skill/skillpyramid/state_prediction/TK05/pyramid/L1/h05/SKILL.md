---
name: state-prediction-tk05-h05
description: |
  Skill: Valve Effect Rules for [A,B,C,D] Tanks with Reused Comparison Logic
---

### Skill: Valve Effect Rules for [A,B,C,D] Tanks

**Applicability:**  
Rules apply only to the observed comparison cases. For example, V3’s effect for LOW is confirmed, but its behavior for other comparisons remains untested.  

**Note:** The trajectory achieves the goal by sequentially applying these rules, but individual steps may have correct changes even if the overall goal is not reached.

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
1. [reuse skill: tank-comparison-adjustment | when: valve opens and comparison is determined | provides: level adjustments based on comparison]
2. Simultaneous Changes: Adjust all affected tanks' levels at once.
3. Clamp to Zero: If any tank's level drops below zero, set it to zero.

## Verification
- Check that all changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
