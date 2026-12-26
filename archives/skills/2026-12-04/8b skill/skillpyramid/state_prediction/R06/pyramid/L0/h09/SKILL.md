---
name: state-prediction-r06-h09
description: |
  Skill: Button Effects and Initial Connections
---

### Skill: Button Effects and Initial Connections

**Rules:**
1. **Button Toggling:** Pressing a button toggles the track between its assigned stations. If the track exists, it is removed; if absent, it is added.
2. **Initial State Connections:**
   - **K1 (AB):** Direct connection exists (track AB is present).
   - **K2 (CD):** No direct connection (track CD is absent).
   - **K3 (BE):** Direct connection exists (track BE is present).

**Applicability:**
- This skill applies to the same instance where the initial track map includes AB, AC, AD, AE, BD, BE, CE. Pressing a button affects only its assigned track, and the initial state determines the starting connections for classification.

**Unresolved Cases:**
- **K2 (CD):** While the initial state shows CD is absent, future steps may involve toggling CD. However, the initial classification remains disconnected.  
- **Indirect Routes:** The skill does not address indirect connections (e.g., A to C via B) unless explicitly required by future tasks.  

**Evidence:**
- Trajectory H09 confirms K1 and K3 toggle existing tracks (AB and BE), while K2 toggles an absent track (CD). This validates the rules and initial classifications.  

**Example:**  
If a button is pressed for K2 (CD) in the initial state, it adds CD (changing the classification from "disconnected" to "direct").
