---
name: state-prediction-r01-h14
description: |
  Skill: Button Press Effects and Track Relationships with Track Classification
---

### Skill: Button Press Effects and Track Relationships

**Rules:**
- **K1 (AB):** Removes the AB track if present; adds it if absent.  
- **K2 (CD):** Removes the CD track if present; adds it if absent.  
- **K3 (BE):** Removes the BE track if present; adds it if absent.  

**Applicability:**
- These rules apply when the button is pressed **once** in the context of the provided trajectory.  
- The rules are derived from the third step of trajectory H14, where pressing **K1** (AB) removed AB from the map.  
- Other steps (e.g., H14's first and second steps) may involve **untested possibilities** due to conflicting observations (e.g., CD and BE tracks persisting after button presses).  

**Unresolved Cases:**
- **K2 (CD):** In the first step of H14, pressing K2 did not remove CD, contradicting the rule. This could indicate an error in the trajectory data or an untested interaction.  
- **K3 (BE):** In the second step, pressing K3 did not add BE, which contradicts the expected behavior. This suggests potential ambiguity in how button presses affect tracks in certain states.  

**Observations:**
- The third step of H14 confirms that pressing K1 (AB) toggles the AB track.  
- The terminal reward of 0 indicates the agent failed to meet the goal (AD and BD) within the budget, possibly due to unintended track removals (e.g., AC in the first step).  
- The skill assumes consistent toggling behavior for K1, K2, and K3, but unresolved contradictions exist for K2 and K3 in other steps.  

**Caveats:**
- A single example (e.g., H14's third step) cannot establish an "always" or "never" rule.  
- The skill assumes the same button-effect mapping (inspection_pairs) holds across all states, but evidence from H14's first and second steps challenges this assumption.

[reuse skill: track-toggle-classification | when: assessing track state | provides: direct/indirect/disconnected classification]

**Workflow**  
1. **Classify Relationship**: Use [reuse skill: track-toggle-classification | when: assessing track state | provides: direct/indirect/disconnected classification] to determine the pre-press relationship between the inspection pair.  
2. **Apply Toggle**:  
   - If classified as **direct**, remove the track.  
   - If classified as **indirect** or **disconnected**, add the track.  

**Verification**  
- Confirm classification matches the map state before the toggle.  
- Validate the toggle action aligns with the track's presence/absence change.  

**Constraints / Guardrails**  
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.  

**Output**  
- Classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- Updated track state after the toggle.
