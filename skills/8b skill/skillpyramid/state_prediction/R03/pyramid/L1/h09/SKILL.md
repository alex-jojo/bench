---
name: state-prediction-r03-h09
description: |
  Determines button press effects by analyzing pre-press relationships via track presence checks
---

### Skill: Button Effects Based on Pre-Press Relationships

**Purpose**  
Evaluate button press outcomes by first classifying inspection pair relationships (direct/indirect/disconnected) through track presence analysis, then applying specific edit rules.

**When to Use**  
- When assessing button press impacts based on the current track map state.  
- Before executing any button action to determine the inspection pair's relationship.  

**Inputs / Expected Context**  
- Current track map (set of present tracks).  
- Inspection pair (e.g., AB, CD, BE) from `inspection_pairs`.  
- Button action (e.g., K1, K2, K3) and its associated edit rules.  

**Workflow**  
1. [reuse skill: track-presence-check | when: determining pre-press relationship | provides: direct/indirect/disconnected classification]  
   - Classify the inspection pair's relationship using track presence analysis.  
2. Apply button-specific rules based on the classified relationship:  
   - **K1 (AB):**  
     - If *disconnected*, add track **AC**.  
     - If *direct* or *indirect*, no change (assumed consistent with observed behavior).  
   - **K3 (BE):**  
     - If **BE** exists → remove it.  
     - If **BE** is absent → add **DE**.  
     - May also remove tracks connected to **B** (e.g., BC, BD) or **E** (e.g., DE) based on state.  
   - **K2 (CD):**  
     - If **BD** exists → remove it.  
     - If **CD** or **AE** is absent → add **CD** or **AE** (prioritize **CD** if both absent).  

**Verification**  
- Confirm track presence/absence matches the classified relationship.  
- Validate button effects align with observed rules (e.g., K1 adds AC when disconnected, K3 toggles BE/DE).  

**Constraints / Guardrails**  
- Assumes inspection pair relationships are stable during button press.  
- Does not handle ambiguous cases (e.g., K3 modifying tracks beyond BE/DE).  
- Requires accurate map state for correct classification.  

**Output**  
- Updated track map after applying the button's edit rule.  
- Classification of the inspection pair's pre-press relationship (direct/indirect/disconnected).
