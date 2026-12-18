---
name: state-prediction-r06-h17
description: |
  Skill: Button Press Effects and Relationship Classification with Track Analysis
---

### Skill: Button Press Effects and Relationship Classification

**Rules:**
- **Button Press Action:** Each button toggles the track corresponding to its inspection pair.
  - **K1 (AB):** Toggles the track AB.
  - **K2 (CD):** Toggles the track CD.
  - **K3 (BE):** Toggles the track BE.

**Applicability:**
- The rule applies to all states, as the button's effect is deterministic (toggle the track). The classification depends on the presence of the track in the pre-press state.

**Unresolved Cases:**
- **Ambiguity in Trajectory:** In the trajectory, pressing K2 (CD) in the first step removes CD despite it not being present. This contradicts the expected toggle behavior, suggesting possible errors in the recorded data or unobserved rules. However, the skill assumes the toggle rule based on the majority of consistent steps (e.g., K3 toggles BE, as seen in the final step).

**Workflow:**
1. **Determine Pre-Press Relationship:**  
   [reuse skill: track-presence-connectivity-check | when: inspecting station pairs | provides: direct/indirect/disconnected classification]  
   Use the track-presence-connectivity-check skill to evaluate the relationship between the inspection pair based on current track presence and connectivity.

2. **Apply Button Press Effect:**  
   Toggle the track corresponding to the inspection pair (e.g., K2 toggles CD).

**Verification:**
- Confirm the classification matches the actual track state and connectivity.
- Validate against observed trajectory data (e.g., initial state of CD being absent and disconnected).

**Constraints / Guardrails:**
- Only evaluates the inspection pair's relationship, not other tracks.
- Assumes tracks are undirected (AB and BA are equivalent).
- Does not account for button press effects, only pre-press state.

**Output:**
- "direct": Track exists between stations
- "indirect": No direct track, but connected via other tracks
- "disconnected": No track or path exists between stations
