---
name: state-prediction-tk10-h13
description: |
  Skill: Valve Effect Rules from Trajectory H13 (Delegates to Shared Adjustment Logic)
---

# Valve Effect Rules from Trajectory H13

## Purpose
Apply trajectory-specific valve effect rules by delegating tank comparison evaluation and level adjustment to the shared "tank-comparison-level-adjustment" skill, while preserving trajectory-specific constraints and untested case notes.

## When to Use
When executing valve operations from trajectory H13, requiring both shared adjustment logic and trajectory-specific validation of untested scenarios.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action | provides: tank level adjustment based on comparison]
2. Validate trajectory-specific constraints:
   - For V1 HIGH: Confirm C does not go negative (clamp to 0 if needed)
   - For V2 HIGH: Confirm D does not go negative (clamp to 0 if needed)
   - For V3 LOW: Confirm D decreases by exactly 1
3. Document unresolved cases from trajectory H13:
   - V1 EQUAL/LOW, V2 EQUAL/LOW, V3 HIGH/EQUAL remain untested and could have different effects

## Verification
- Confirm shared adjustment logic produces expected changes for tested cases (V1 HIGH, V2 HIGH, V3 LOW)
- Verify trajectory-specific clamping behavior for negative levels
- Note unresolved cases as potential deviations from shared logic

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Trajectory-specific clamping rules take precedence over shared logic when conflicts arise
- Unresolved cases must be explicitly documented as untested

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory H13's valve effect rules, with unresolved cases noted
