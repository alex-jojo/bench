---
name: state-prediction-r05-h05
description: |
  Provisional Skill for Button Actions in Track Map Editing
---

### Provisional Skill for Button Actions in Track Map Editing

**Observed Rules:**
- **K1 (AB):**  
  - When **A and B are disconnected**, pressing K1 **adds a track** between them (e.g., step 5: added AB).  
  - When **A and B are indirectly connected** (e.g., via C or D), pressing K1 **removes a track** connected to A (e.g., step 3: removed AC).  

- **K2 (CD):**  
  - When **C and D are directly connected**, pressing K2 **removes CD** (step 1).  
  - When **C and D are indirectly connected** (e.g., via A), pressing K2 **adds a track** connected to C (e.g., step 2: added BC).  

- **K3 (BE):**  
  - When **B and E are disconnected**, pressing K3 **adds a track** connected to E (e.g., step 6: added CE).  
  - When **B and E are indirectly connected** (e.g., via C), pressing K3 **adds a track** between B and E (step 7: added BE).  

**Applicability:**  
- These rules apply to the trajectory H05, where button presses modify tracks based on the connectivity status of the inspection pair's stations. However, the exact track affected (e.g., BC in step 2) depends on the current map state and may not strictly align with the inspection pair.  

**Unresolved Cases:**  
- The effect of pressing K2 (CD) when **C and D are indirectly connected** (step 2) adds **BC** instead of CD, which is not directly tied to the inspection pair. This suggests the rule may involve indirect track adjustments or contextual dependencies not fully captured by the current data.  
- Similarly, K1's removal of AC in step 3 (when AB is indirectly connected) lacks a clear pattern, requiring further testing to confirm.  

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent) via the reuse skill.
- For disconnected states, verify a connecting track is added (direct or via intermediate station) as per the reuse skill's output.

## Constraints / Guardrails
- This skill assumes the inspection pair is correctly mapped to the button.
- Relies on `toggle-inspection-pair-track` to handle edge cases like indirect relationship adjustments or ambiguous track selections.
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path).

## Output
- Updated track map with the inspection pair's track toggled based on relationship state, as determined by the `toggle-inspection-pair-track` skill.
