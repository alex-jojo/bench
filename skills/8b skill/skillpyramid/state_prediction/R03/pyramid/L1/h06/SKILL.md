---
name: state-prediction-r03-h06
description: |
  Determines button effects using track presence checks and inspection pair relationships.
---

### Skill: Button Effects Based on Inspection Pairs

**Purpose**  
Determine the effect of button presses on track maps by analyzing pre-press relationships and applying inspection pair-specific edits.

**When to Use**  
- When evaluating button press outcomes based on track presence and connectivity.  
- For analyzing how inspection pair relationships (direct/indirect/disconnected) influence track modifications.

**Inputs / Expected Context**  
- Current track map state (set of present tracks).  
- Inspection pair (e.g., AB, CD, BE) and button action (e.g., K1, K2, K3).  

**Workflow**  
1. [reuse skill: track-presence-check | when: pre-press check | provides: track presence]  
   - Classify the inspection pair's relationship (direct/indirect/disconnected) using track presence analysis.  
2. Apply button effects based on inspection pair relationships:  
   - **K1 (AB)**: Toggle **BE** track  
   - **K2 (CD)**: Toggle **CD** track  
   - **K3 (BE)**: Toggle **DE** track  

**Verification**  
- Confirm track presence/absence via track-presence-check.  
- Validate button effect consistency with observed patterns.  

**Constraints / Guardrails**  
- Relies on accurate track-presence-check for initial state determination.  
- Assumes inspection pair relationships align with observed patterns.  

**Output**  
- Updated track map state after applying the button's effect.  
- Classification of the inspection pair's pre-press relationship.
