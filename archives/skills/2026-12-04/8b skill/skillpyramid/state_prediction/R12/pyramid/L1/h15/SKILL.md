---
name: state-prediction-r12-h15
description: |
  Evaluates the effect of pressing K1 (AB) on station relationships, leveraging track presence analysis
---

### Skill:  
**Rule:** Pressing **K1 (AB)** toggles the track between **A** and **B**, altering their relationship from **indirect** to **direct** or vice versa. This effect is determined by evaluating the current map state using a reusable track relationship checker.

**Applicability:**  
- **K1** (AB) changes the relationship between **A** and **B** based on track presence.  
- Requires a complete map state to assess pre- and post-press connectivity.  

**Workflow**  
1. [reuse skill: track-relationship-checker | when: pre-press state | provides: direct/indirect/disconnected classification]  
2. If **A** and **B** are **indirectly** connected:  
   - Pressing **K1** adds a direct track, changing the relationship to **direct**.  
3. If **A** and **B** are **disconnected** or **directly** connected:  
   - Pressing **K1** toggles the track, potentially altering the relationship.  

**Verification**  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that the toggle effect aligns with the observed trajectory (H15).  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Requires a complete and accurate map state for reliable classification.  
- Does not account for button press effects beyond the toggle logic.  

**Output**  
- Updated relationship state after pressing **K1 (AB)**.
