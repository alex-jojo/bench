---
name: state-prediction-r01-h16
description: |
  Classifies track relationships using track-toggle-classification for pre-press state analysis
---

### Skill: Track Relationship Classification Based on Button Presses

**Rules:**
1. **Direct Connection:** If the track specified by the button (e.g., K1: AB) is **present** before the press, the stations are **directly connected** (regardless of other paths).
2. **Indirect/Disconnected:** If the track is **absent**, the relationship depends on other tracks:
   - **Indirect:** Stations are connected via other tracks (e.g., B-E via D when BE is absent but BD and DE exist).
   - **Disconnected:** No path exists between stations (e.g., A-B when AB is absent and no other connections involve A or B).

**Applicability:**
- This rule applies to all button presses (K1, K2, K3) in this instance.
- The presence of other tracks (e.g., BD, DE, BC) determines whether the relationship is indirect or disconnected when the inspected track is absent.

**Unresolved Cases:**
- **Indirect vs. Disconnected:** When the inspected track is absent, the relationship could be indirect (if other tracks provide a path) or disconnected (if no such path exists). The trajectory does not provide enough evidence to distinguish these cases definitively in all scenarios (e.g., A-B in step 5 is disconnected, but other cases may vary).

**Evidence from Trajectory H16:**
- **K3 (BE):** 
  - Present (step 1): Direct (B-E).
  - Absent (step 2): Indirect (B-E via D).
- **K1 (AB):** 
  - Absent (step 5): Disconnected (A-B no path).
- **K2 (CD):** 
  - Absent (step 6): Indirect (C-D via B).
  - Absent (step 7): Indirect (C-D via B).

**Conclusion:** The skill supports classifying relationships as direct when the track is present and indirect/disconnected when absent, depending on other tracks. However, the evidence does not rule out all possibilities for indirect/disconnected cases.

## Purpose
Classifies the relationship between stations in an inspection pair before a button press using track toggle logic.

## When to Use
- When assessing the state of a track before a button press.
- When determining the effect of a button press on connectivity.

## Inputs / Expected Context
- The current map state (track presence/absence).
- The inspection pair assigned to the button (e.g., "AB", "CD", "BE").

## Workflow
1. [reuse skill: track-toggle-classification | when: checking track presence | provides: classification and toggle]
2. Use the classification result to determine the relationship state (direct, indirect, disconnected).
3. Apply the toggle action to the track based on its presence/absence.

## Verification
- Confirm the track's presence/absence matches the toggle action.
- Validate the classification aligns with the map state before the press.

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.
- Assumes the same button and relationship always select the same edit.
- Does not account for indirect paths unless explicitly tracked.

## Output
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.
- The updated track state after the toggle.
