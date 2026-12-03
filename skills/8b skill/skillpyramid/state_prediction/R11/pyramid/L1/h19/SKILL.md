---
name: state-prediction-r11-h19
description: |
  Predicts station relationships after button presses using track toggling
---

### Skill: Button Press Effects and Station Relationships  
**Purpose**  
Predicts whether an inspection pair is directly connected, disconnected, or indirect after a button press, using track toggling logic.

**When to Use**  
- When analyzing the effect of a single button press on station relationships.  
- Assumes the same toggle behavior for all buttons as defined in `inspection_pairs`.

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press | provides: toggle track]  
3. Check the presence of the track between the pair in the updated map.  
4. Classify the relationship:  
   - **Direct**: Track is present.  
   - **Disconnected**: Track is absent.  
   - **Indirect**: Not applicable for inspection pairs.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Classification result (direct/disconnected/indirect) for the inspection pair.  
- Updated track state with the toggled track's presence/absence.
