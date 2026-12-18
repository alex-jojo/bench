---
name: state-prediction-r09-h11
description: |
  Skill: Button Effect Rules and Relationship Classification
---

### Skill: Button Effect Rules and Relationship Classification

**Supported Rules:**
1. **K1 (AB):** Toggles the presence of **AE** and **AB**.  
   - If **AE** is present, pressing K1 removes it.  
   - If **AB** is absent, pressing K1 adds it.  
2. **K2 (CD):** Toggles the presence of **CD** and **BD**.  
   - If **CD** is present, pressing K2 removes it.  
   - If **BD** is absent, pressing K2 adds it.  
3. **K3 (BE):** Toggles the presence of **BE**.  
   - If **BE** is present, pressing K3 removes it.  

**Applicability:**  
These rules are derived from the trajectory H11, where each button press consistently toggled specific tracks. For example, pressing K1 removed **AE** (step 1) and added **AB** (step 4), while K2 removed **CD** (step 2) and added **BD** (step 3). K3 removed **BE** (step 5).  

**Relationship Classification Pre-Press:**  
- **K1 (AB):** Before the press, the stations A and B are **disconnected** (no direct track AB or indirect route via other stations).  
- **K2 (CD):** Before the press, stations C and D are **directly connected** (track CD exists).  
- **K3 (BE):** Before the press, stations B and E are **disconnected** (no direct track BE or indirect route).  

**Unresolved Cases:**  
- The rules assume specific track toggles based on the given trajectory. If the initial state differs, the effect might vary.  
- The relationship classification depends on the current track configuration, which may not always align with the inspection pair's direct connection.  

**Evidence:**  
- Trajectory H11 confirms the toggling behavior for all buttons.  
- The terminal reward (1) indicates the goal was achieved via these rules.  

**Example:**  
If K1 is pressed when AE is absent and AB is absent, it adds AB (direct connection). If pressed again, it removes AB (disconnected).  

**Conclusion:**  
This skill enables prediction of track changes and relationship states by applying the toggling rules derived from the observed trajectory. Always verify the current track configuration to classify relationships accurately.
