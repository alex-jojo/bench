---
name: state-prediction-tk10-h07
description: |
  Provisional Skill for Trajectory H07 with Reused Comparison Logic
---

# Provisional Skill for Trajectory H07

## Purpose
Predict water level changes for trajectory H07 using valve-specific rules and a reusable comparison adjustment mechanism.

## When to Use
When simulating water level changes for trajectory H07, particularly when valves V1 or V2 are opened and tank levels need adjustment based on comparison states.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve is opened | provides: updated tank levels based on comparison]
2. Apply the resulting tank levels from the reuse reference.
3. Apply trajectory-specific overrides for H07:
   - For V1: Force Tank B to decrease by 1 (confirmed in steps 2 and 6 of H07)
   - For V2: Explicitly leave Tanks B and C unchanged (confirmed in steps 1, 3, 4, and 5 of H07)
4. Document unresolved anomaly: Tank D increases by 1 in every step despite no V3 activation.

## Verification
- Confirm V1 reduces B by 1 and V2 leaves B/C unchanged as per H07 observations
- Ensure tank D's unexplained increases are documented as open anomalies
- Validate no tank levels fall below 0 after adjustments
- Verify that trajectory-specific overrides are applied after the shared comparison logic

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Preserves H07-specific observations about D tank anomalies
- Delegates core comparison logic to reusable skill
- Trajectory overrides must be applied after shared logic execution

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory-specific adjustments and documented anomalies
