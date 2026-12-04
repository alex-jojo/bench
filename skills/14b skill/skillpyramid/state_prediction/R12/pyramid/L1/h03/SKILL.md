---
name: state-prediction-r12-h03
description: |
  Skill for instance with CD toggle reuse and AE/BD track modifications
---

# State Prediction for Instance H03

## Purpose
Predict track map changes for button presses in trajectory H03, including AE/BD additions and CD toggle based on relationship state.

## When to Use
When executing button presses in trajectory H03:
- **K1** adds AE track
- **K2** [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button press | provides: toggle CD track based on pre-press relationship]
- **K3** adds BD track

## Inputs / Expected Context
- Current track map state
- Inspection pairs: K1=AB, K2=CD, K3=BE
- Relationship classification for CD (direct/indirect/disconnected) when K2 is pressed

## Workflow
1. For **K1** button press:
   - Add track AE to the map
   - No other track modifications occur

2. For **K2** button press:
   - Delegates to [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button press | provides: toggle CD track based on pre-press relationship]
   - CD track is toggled based on C-D relationship state

3. For **K3** button press:
   - Add track BD to the map
   - No other track modifications occur

## Verification
- Confirm AE is added after K1 press
- Confirm CD track is toggled after K2 press (presence/absence flipped)
- Confirm BD is added after K3 press
- Ensure no unintended track modifications occur

## Constraints / Guardrails
- K1/K3 actions only affect AE/BD tracks respectively
- K2 action only affects CD track
- Relationship classification for CD must be accurate for K2 toggling
- Discrepancy noted: K1's inspection pair is AB but adds AE; this may require further validation

## Output
- Updated track map with AE/BD added or CD toggled as per button press
- Final map state validated against trajectory H03 requirements
