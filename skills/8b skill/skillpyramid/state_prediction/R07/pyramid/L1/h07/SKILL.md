---
name: state-prediction-r07-h07
description: |
  Analyzes button press effects on track relationships with reuse of toggle-inspection-pair-track
---

# Button Press Effect on Track Relationships  

## Purpose
Analyzes how button presses modify track relationships between inspection pair stations, using a reusable toggle operation.

## When to Use
When evaluating the impact of button presses (K1, K2, or K3) on track connectivity, particularly when the inspection pair's pre-press relationship is ambiguous or inconsistent with observed outcomes.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current map state (track presence/absence)
- Trajectory data showing post-press map changes

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]
2. Identify the inspection pair (e.g., "AB" for K1).
3. Check the pre-press relationship between the inspection pair's stations.
4. Apply the toggle operation as defined by the inspection pair's rule (K1 → AB, K2 → CD, K3 → BE).
5. Compare the expected post-press state with observed trajectory data.
6. Document discrepancies, such as the K3 press in H07 where DE was added instead of BE.

## Verification
- Confirm the toggle operation matches the inspection pair's rule.
- Validate that observed edits align with expected track modifications.
- Flag inconsistencies for further investigation.

## Constraints / Guardrails
- Relies on the toggle-inspection-pair-track skill for deterministic track toggling.
- Does not resolve contradictions between expected and observed outcomes.
- Maintains original analysis of edge cases and trajectory discrepancies.

## Output
Analysis of the button press's effect on track relationships, including pre-press relationship classification and comparison with observed edits.
