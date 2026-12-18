---
name: state-prediction-r06-h18
description: |
  Skill: Button Action Rules with Reused Relationship Classification
---

### Skill: Button Action Rules with Reused Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles the AB track. If AB is absent, it is added; if present, it is removed.
- **K2 (CD):** Toggles the CD track. If CD is absent, it is added; if present, it is removed.
- **K3 (BE):** Toggles the BE track. If BE is absent, it is added; if present, it is removed.

**Applicability:**
- Each button press **always** toggles the track corresponding to its inspection pair (AB, CD, BE). 
- The relationship (direct, indirect, disconnected) is determined **before** the button press via a reused skill.

**Workflow:**
1. **Identify Inspection Pair:** Determine the stations associated with the pressed button (e.g., K2 → CD).
2. **Classify Relationship:** Use [reuse skill: track-presence-connectivity-check | when: determining pre-press relationship | provides: track presence and indirect connectivity evaluation] to classify the relationship (direct/indirect/disconnected) based on current track presence.
3. **Apply Button Action:** Toggle the track for the inspection pair (add if absent, remove if present).

**Verification:**
- Confirm the relationship classification matches the output of the reused skill.
- Validate that the button action correctly toggles the track state.

**Constraints / Guardrails:**
- Only evaluates the inspection pair's relationship, not other tracks
- Assumes tracks are undirected (AB and BA are equivalent)
- Does not account for button press effects, only pre-press state
