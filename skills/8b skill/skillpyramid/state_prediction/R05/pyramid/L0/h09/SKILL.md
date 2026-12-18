---
name: state-prediction-r05-h09
description: |
  Skill: Track Toggle Based on Inspection Pairs
---

### Skill: Track Toggle Based on Inspection Pairs

**Rules:**
- **K1 (AB):** Toggles the track between A and B.  
  - **Before press:** If AB is absent → **disconnected**.  
  - **After press:** AB is added (direct) or removed (disconnected).  
- **K2 (CD):** Toggles the track between C and D.  
  - **Before press:** If CD is present → **direct**; if absent → **disconnected**.  
- **K3 (BE):** Toggles the track between B and E.  
  - **Before press:** If BE is absent → **disconnected**; if present → **direct**.  

**Applicability:**  
- The same button always toggles its assigned track (e.g., K1 toggles AB).  
- The pre-press relationship depends on the presence of the track in the current map.  

**Unresolved Cases:**  
- **K1's effect in the trajectory:** The first step shows pressing K1 removing AC, not toggling AB. This contradicts the rule, suggesting an untested possibility that button presses may indirectly affect other tracks (e.g., via connectivity constraints). However, the evidence from the trajectory (e.g., K2 toggling CD, K3 toggling BE) supports the rule-based interpretation.  

**Example from Trajectory (H09):**  
- **Step 1 (K1):** Before press, AB is absent → **disconnected**.  
- **Step 2 (K2):** Before press, CD is present → **direct**.  
- **Step 3 (K3):** Before press, BE is absent → **disconnected**.  

**Conclusion:**  
The skill assumes direct track toggling per inspection pairs. While the trajectory's first step appears to contradict this, the consistent behavior of K2 and K3 supports the rule. The untested possibility of indirect effects (e.g., K1 removing AC) remains unresolved but is not ruled out by the evidence.
