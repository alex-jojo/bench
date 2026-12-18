---
name: state-prediction-r03-h05
description: |
  Analyzes button press effects and classifies pre-press relationships using track presence checks.
---

### Skill: Button Press Effects and Relationship Classification

**Rules:**  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Applicability:**  
- **K1 (AB):** Before the first button press in the trajectory (H05), the stations A and B are **indirectly connected** via D or E (tracks AD, AE, BD, BE). Pressing K1 toggles the AB track, adding it if absent or removing it if present.  

**Inputs / Expected Context**  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  
- The button action (e.g., K1, K2, K3).  

**Workflow**  
1. [reuse skill: track-presence-check | when: pre-press state | provides: direct/indirect/disconnected classification]  
2. Based on the inspection pair and button action:  
   a. If K1 (AB): Toggle AB track.  
   b. If K2 (CD): Toggle CD track.  
   c. If K3 (BE): Toggle BE track.  
3. Analyze trajectory changes to validate track modifications against observed state transitions.  
4. Classify the pre-press relationship using the result from Step 1.  

**Verification**  
- Confirm the track presence check result matches the initial map state.  
- Validate that the button press effect aligns with the inspection_pair mapping.  

**Constraints / Guardrails**  
- Assumes the map state is accurate and up-to-date.  
- Only evaluates direct track presence; indirect paths require separate analysis.  
- Handles discrepancies between expected and observed track changes as potential data inconsistencies.  

**Output**  
- **Direct/Indirect/Disconnected**: Classification of the inspection pair's pre-press relationship.  
- **Track modification**: Result of the button press (added/removed track).
