---
name: state-prediction-r11-h04
description: |
  Classifies track relationships based on pre-press map state using toggle operation
---

### Skill: Track Relationship Classification Based on Button Press Context

**Purpose**  
Classify the connectivity between assigned stations as direct, indirect, or disconnected based on the map state before a button press.

**When to Use**  
- When evaluating track relationships before executing a button press.  
- When determining connectivity states for classification tasks.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- [reuse skill: toggle-track-between-stations | when: checking track presence | provides: track existence status]  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: checking track presence | provides: track existence status] to determine if the direct track exists.  
3. If the direct track exists → classify as **direct**.  
4. If the direct track is absent:  
   a. Check for indirect paths through other tracks.  
   b. If an indirect path exists → classify as **indirect**.  
   c. If no indirect path exists → classify as **disconnected**.  

**Verification**  
- Confirm classification matches the map state before the button press.  
- Ensure no changes to tracks outside the inspection_pair assignment.  

**Constraints / Guardrails**  
- Classification depends solely on the map state **before** the button press.  
- Indirect paths require existing alternative routes (e.g., A-B via C-D).  
- The same button always toggles the same track, but classification is pre-press.  

**Output**  
- Classification result: "direct", "indirect", or "disconnected".  
- No modifications to track states.
