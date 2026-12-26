---
name: state-prediction-r01-h08
description: |
  Provisional Skill: Button Press Toggles Track Between Assigned Pair
---

### Provisional Skill: Button Press Toggles Track Between Assigned Pair

**Observations from Trajectory H08:**
- **K1 (AB):** 
  - Step 1: AB was present (direct), pressing K1 removed it. 
  - Step 4: AB was absent (disconnected from E via other routes), pressing K1 removed a different track (DE). This inconsistency suggests a potential data error or untested edge case.
- **K3 (BE):** 
  - Step 5: BE was absent (disconnected), pressing K3 added BE. 
  - Step 2: BE was absent (indirectly connected via B-D-C-E), but pressing K3 removed DE instead of adding BE. This contradicts the toggle hypothesis and may indicate a data inconsistency.

**Supported Rules:**
- **Toggle Rule:** Pressing a button toggles the track between its assigned pair (add if absent, remove if present). This is confirmed in:
  - **K1 (AB):** Step 1 (removal of AB when present).
  - **K3 (BE):** Step 5 (addition of BE when absent).
- **Unresolved Cases:**
  - **Step 2 (K3):** The removal of DE (not part of BE) violates the toggle rule. This could be a data error or an untested scenario where the button affects unrelated tracks under certain conditions.
  - **Step 3 (K2):** Pressing K2 (CD) when CD was present did not remove it, conflicting with the toggle rule. This may indicate an untested possibility or a data inconsistency.

# Toggle Inspection Pair Track (Delegated)

## Purpose
Provide a provisional skill that delegates track toggling between inspection pairs to the atomic `toggle-inspection-pair-track` operation.

## When to Use
When a button (K1, K2, or K3) is pressed, and the goal is to add/remove the direct track between its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- The current state of the track map
- The button pressed (K1, K2, or K3)
- The inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle]
2. Verify the toggle operation's outcome against the inspection pair's stations.

## Verification
- Confirm that the track between the inspection pair's stations is toggled (added if absent, removed if present).
- Ensure no other tracks are modified as part of this operation.

## Constraints / Guardrails
- This operation applies only to the direct track between the inspection pair's stations.
- Does not affect indirect connections or other tracks.
- Assumes the inspection pair mapping is accurate (AB for K1, CD for K2, BE for K3).

## Output
The track map with the direct track between the inspection pair's stations toggled (added or removed).
