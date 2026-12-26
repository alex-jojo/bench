---
name: button-action-relationship-toggle
description: |
  Abstract Skill for Button Press Effects Based on Inspection Pair Connectivity
---

### Abstract Skill for Button Press Effects Based on Inspection Pair Connectivity

**Purpose**  
Define a general framework for button press actions that modify the track map based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to the button.

**When to Use**  
When executing a button press (K1, K2, K3) in a track map manipulation task, and the inspection pair's relationship state (direct/indirect/disconnected) needs to determine the edit operation.

**Inputs / Expected Context**  
- Current track map state  
- Inspection pair assigned to the button (e.g., AB for K1)  
- Pre-press relationship classification of the inspection pair (direct, indirect, disconnected)  

**Workflow**  
1. **Classify the relationship** of the inspection pair (direct, indirect, disconnected).  
2. **Determine the edit operation** based on the relationship:  
   - If **direct**: Remove the inspection pair's track (if present) or modify an auxiliary track.  
   - If **indirect**: Add the inspection pair's track or modify a track on the indirect path.  
   - If **disconnected**: Add the inspection pair's track or modify an auxiliary track to connect the pair.  
3. **Execute the edit** on the track map.  

**Verification**  
- Confirm that the edit aligns with the pre-press relationship classification of the inspection pair.  
- Ensure the track map state reflects the intended modification (e.g., track added/removed).  

**Constraints / Guardrails**  
- Specific edit targets (e.g., which track to add/remove) depend on the button and relationship state, as defined in lower-level skills.  
- This abstract skill does not dictate exact tracks but provides the logical framework for relationship-based toggling.  
- Ambiguities in edit selection (e.g., indirect paths) require fallback rules or additional context from lower-level skills.  

**Output**  
A modified track map where the button press action has been applied according to the inspection pair's pre-press relationship state.
