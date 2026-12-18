---
name: state-prediction-r01-h11
description: |
  Determines pre-press relationship for inspection pair BE using track presence and connectivity checks
---

### Skill: State Prediction - H11 (BE Inspection Pair)

**Purpose**  
Evaluates the pre-press relationship between stations B and E for button K3 using track presence and connectivity rules.

**When to Use**  
- When analyzing the initial state of inspection pair BE  
- Before applying the K3 button press that toggles the BE track  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AC", "BD", "CD", "DE"])  
- Inspection pair BE  
- Button K3 action definition (toggles BE track)  

**Workflow**  
1. **Check Relationship**:  
   [reuse skill: track-presence-and-connectivity-checker | when: "BE inspection" | provides: "direct/indirect/disconnected classification"]  
   - Delegates to the track-presence-and-connectivity-checker skill to classify BE as direct, indirect, or disconnected.  

2. **Apply K3 Rule**:  
   - Pressing K3 toggles the BE track.  
   - In the initial state, BE is absent, so the edit targets adding BE.  

**Verification**  
- Confirm the checker skill returns "indirect" for BE with tracks AC, BD, CD, DE.  
- Validate that K3's edit correctly targets the BE track.  

**Constraints / Guardrails**  
- Requires accurate track configuration input.  
- Assumes the checker skill's logic is correctly implemented.  
- Cannot resolve trajectory inconsistencies (e.g., DE modification) without additional rules.  

**Output**  
- **Classification**: Indirect (B-E connected via D)  
- **Edit**: Add BE track when K3 is pressed
