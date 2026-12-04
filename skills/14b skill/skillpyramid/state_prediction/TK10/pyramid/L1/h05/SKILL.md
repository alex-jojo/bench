---
name: state-prediction-tk10-h05
description: |
  Skill: Valve Action Rules from Trajectory H05 (delegated to shared adjustment logic)
---

# Valve Action Rules from Trajectory H05

## Purpose
Apply trajectory-specific valve adjustments by delegating tank comparison and level updates to a shared reusable skill.

## When to Use
When executing valve actions from trajectory H05, requiring tank-level adjustments based on predefined rules.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: updated tank levels]
2. Return the updated tank levels from the shared adjustment skill

## Verification
- Confirm the shared skill correctly evaluates comparison states (HIGH/EQUAL/LOW) for the valve's assigned tanks
- Ensure the shared skill applies adjustments according to trajectory H05's rules:
  - V1 (A-B): EQUAL → B +1
  - V2 (B-C): HIGH → A +1, B -1, D -1
  - V3 (C-D): LOW → D -1
- Verify no tank levels fall below 0 after adjustments

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Unresolved cases (e.g., V1 HIGH/LOW, V2 EQUAL/LOW, V3 HIGH/EQUAL) remain untested but follow the shared skill's logic
- No observed contradictions in H05

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory H05's valve-specific adjustments
