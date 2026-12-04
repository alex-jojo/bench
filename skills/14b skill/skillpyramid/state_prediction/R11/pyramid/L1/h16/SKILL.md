---
name: state-prediction-r11-h16
description: |
  Provisional Skill for Button Press Effects with Shared Toggle Logic
---

# Provisional Skill for Button Press Effects with Shared Toggle Logic

## Purpose
Handle button press effects by delegating track toggling between inspection pair stations (AB, CD, BE) using the shared `track-toggle-inspection-pair` mechanism, while addressing unresolved edge cases.

## When to Use
- When pressing K1 (AB), K2 (CD), or K3 (BE) to toggle tracks between their assigned inspection pairs.
- When verifying track state changes or diagnosing inconsistencies in toggle behavior.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks AB, CD, BE).
- Button press action (K1, K2, or K3).
- Inspection pair mappings: K1 → AB, K2 → CD, K3 → BE.

## Workflow
1. Identify the button press (K1, K2, or K3) and its assigned inspection pair (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button pressed | provides: toggle track presence between inspection pair stations].
3. Confirm the track between the pair has been toggled (added if absent, removed if present).
4. If the resulting track map does not match expected goals, investigate:
   - Potential mislabeling of button-to-pair mappings (e.g., K1 mistakenly toggling BE instead of AB).
   - Unexplained track additions (e.g., AC) not tied to any inspection pair.

## Verification
- Track between inspection pair stations is toggled (presence/absence flipped).
- All other tracks remain unchanged.
- Unresolved discrepancies (e.g., AC addition) are logged for further analysis.

## Constraints / Guardrails
- Only modifies tracks for the inspection pair assigned to the pressed button.
- Does not handle tracks outside AB, CD, BE (e.g., AC).
- Assumes consistent button-to-pair mappings across all states.

## Output
- Updated track map with toggled inspection pair track (AB, CD, or BE).
- Documentation of unresolved edge cases (e.g., mislabeled toggles, unexplained track additions).

## Unresolved Cases
- **Step 3 (H16):** Pressing K1 (AB) in the absence of AB should add AB, but data shows BE added instead. This may indicate a mislabeled key (e.g., K3) or unobserved interaction.
- **AC Track Addition:** Goal includes track AC, which is not in any `inspection_pairs`. This suggests an untested mechanism or data error requiring investigation.
