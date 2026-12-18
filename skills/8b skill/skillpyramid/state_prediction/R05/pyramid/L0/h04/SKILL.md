---
name: state-prediction-r05-h04
description: |
  Skill: Button Effects Based on Inspection Pairs and Track Connectivity
---

### Skill: Button Effects Based on Inspection Pairs and Track Connectivity

**Supported Rules:**
1. **K1 (AB):** Removes a track connected to **A** when the relationship between **A** and **B** is **indirect** (i.e., no direct track exists between them).  
   - *Example:* In the initial state, **A** is connected to **C** and **E**, and **B** is connected to **C** and **D**. The indirect path **A-C-B** exists. Pressing **K1** removes **AC**, breaking the indirect connection between **A** and **B**.  

2. **K2 (CD):** Removes a track connected to **C** or **D** when the relationship between **C** and **D** is **direct** (i.e., a track exists between them).  
   - *Example:* Initially, **CD** is present (direct). Pressing **K2** removes **CD**, and later removes **BD** (connected to **D**) when **CD** is absent.  

3. **K3 (BE):** Adds or removes a track connected to **B** or **E** based on the current state.  
   - *Example:* Pressing **K3** adds **CE** (connected to **C** and **E**) and later adds **BE** (direct connection), then removes **BE** when the goal is achieved.  

**Applicability:**  
- These rules are derived from the trajectory **H04**, where button presses modify tracks connected to the inspection pair's stations. The relationship (direct/indirect/disconnected) between the inspection pair's stations determines the edit's effect.  

**Unresolved Cases:**  
- The exact mechanism for selecting which track to modify (e.g., **K1** removing **AC** over **AE**) remains unclear. It may depend on the order of tracks in the initial state or other implicit rules not explicitly stated.  
- The interaction between multiple button presses (e.g., **K3** toggling **CE** and **BE**) requires further analysis to generalize.  

**Observations:**  
- The trajectory demonstrates that **K1** and **K2** remove tracks connected to their inspection pair's stations when the relationship is direct, while **K3** dynamically adds/removes tracks connected to **B** or **E**.  
- The terminal reward (success) confirms that the edits align with the goal **["BC", "BE", "CE"]** after six steps.  

This skill is applicable to future tasks in the same instance, provided the initial map and inspection pairs remain consistent.
