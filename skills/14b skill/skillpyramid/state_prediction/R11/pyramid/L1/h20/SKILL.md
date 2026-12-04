---
name: state-prediction-r11-h20
description: |
  Provisional Skill with Track Toggle Reuse
---

### Provisional Skill

**Observations:**
- **K1 (AB)** toggles the track between A and B. Supported by steps 2 (removal) and 5 (possible addition, though inconsistent with recorded outcome).
- **K2 (CD)** toggles the track between C and D. Confirmed in steps 1 (add) and 4 (remove).
- **K3 (BE)** toggles the track between B and E. Step 3 suggests this, but the recorded outcome shows AE added instead of BE (possibly a data inconsistency).

**Supported Rules:**
- Pressing a key toggles the track between its assigned stations (AB, CD, BE). This aligns with steps 1, 2, and 4.
- **Unresolved Case:** Step 3's outcome (adding AE instead of BE) contradicts the expected behavior of K3 (BE). This may indicate a data error or an untested edge case (e.g., interaction with other tracks).

**Applicability:**
- Rules apply when the inspection pair is directly connected (remove) or disconnected (add). Confirmed for K1 and K2; K3's behavior is uncertain due to step 3's inconsistency.

**Citations:**
- **H20, steps 1–4** confirm K1 and K2's toggle behavior.
- **H20, step 3** introduces an unexplained deviation for K3.

# Provisional Skill with Track Toggle Reuse

## Purpose
Provisional skill for track prediction with delegated toggle operation for inspection pairs.

## When to Use
When analyzing button press outcomes for inspection pairs (K1, K2, K3) and verifying track state changes, with the core toggle logic handled by the shared `track-toggle-inspection-pair` skill.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)
- Recorded action outcomes (e.g., steps 1–5)

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between pair]
3. Verify the outcome against recorded steps, noting discrepancies like step 3's AE addition instead of BE toggle.

## Verification
Confirm that the track between the inspection pair's stations has been flipped (removed if present, added if absent) via the `track-toggle-inspection-pair` skill, and document any inconsistencies in recorded outcomes.

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations (delegated to `track-toggle-inspection-pair`).
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit.
- Retains documentation of unresolved cases (e.g., step 3's AE addition).

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence in the current state, with documentation of any discrepancies in recorded outcomes.
