---
name: state-prediction-r07-h03
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Button Effects Based on Trajectory H03:**

- **K1 (AB):**  
  - When **A and B are disconnected** (e.g., initial state with tracks BD, CD), pressing K1 **adds a track connecting A to C** (AC).  
  - When **A and B are indirectly connected** (e.g., tracks AC, BD, CD), pressing K1 **removes BD**.  
  - *Uncertain:* Whether this reflects a pattern of toggling tracks involving A or B, or if it depends on other contextual factors.  

- **K2 (CD):**  
  - When **C and D are directly connected** (e.g., tracks AC, CD), pressing K2 **removes CD**.  
  - When **C and D are disconnected** (e.g., tracks AC, DE), pressing K2 **adds BE**.  
  - *Uncertain:* Whether this reflects a toggle of the CD track or a conditional addition/removal based on other connections.  

- **K3 (BE):**  
  - When **B and E are disconnected** (e.g., tracks AC), pressing K3 **adds DE**.  
  - *Uncertain:* Whether this reflects an attempt to connect B to E via D, or a direct toggle of BE (though BE is not present in the after state).  

**Supported Rules:**  
- **K1** toggles tracks involving **A** or **B** (AC, BD) depending on the current connectivity between A and B.  
- **K2** toggles **CD** when directly connected, but adds **BE** in a later state (possibly due to a different condition).  
- **K3** adds **DE** when B and E are disconnected, suggesting an indirect connection attempt.  

**Unresolved Cases:**  
- The exact logic for **K2** and **K3** effects (e.g., why CD is removed and BE added) remains unclear.  
- The inconsistency between inspection pairs (AB, CD, BE) and the tracks modified (AC, BD, DE, BE) suggests potential ambiguity in the mapping or state-dependent behavior.  

**Evidence from Trajectory H03:**  
- K1 toggled AC (added) and BD (removed) in different states.  
- K2 removed CD and later added BE.  
- K3 added DE when B and E were disconnected.  

**Conclusion:**  
Pressing a button toggles or adds tracks involving the inspection pair’s stations, but the exact mechanism depends on the current map state. Further data is needed to confirm consistent rules.
