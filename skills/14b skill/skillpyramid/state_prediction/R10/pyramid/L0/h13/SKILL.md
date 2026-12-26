---
name: state-prediction-r10-h13
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules:**
- **K3 (BE):**  
  - If the relationship between **B** and **E** is **indirect**, pressing **K3** adds the **BE** track (direct connection).  
  - Example: Step 4 (before: B-E connected via C; after: BE added).  

- **K2 (CD):**  
  - If the relationship between **C** and **D** is **indirect** (connected via E), pressing **K2** removes a track (e.g., **DE**) that is part of the indirect path.  
  - Example: Step 1 (before: C-D connected via E; after: DE removed).  

- **K1 (AB):**  
  - If the relationship between **A** and **B** is **indirect**, pressing **K1** adds a track (e.g., **BD**) connected to one of the inspection pair’s stations (**B**).  
  - Example: Step 6 (before: A-B connected via C/E; after: BD added).  

**Unresolved Cases:**  
- **K2 (CD)** with **disconnected** relationship (C-D not connected) adds **BC** (connected to C). This may indicate a rule to add a track connected to the inspection pair’s station (C), but further evidence is needed to confirm.  
- **K3 (BE)** with **direct** relationship (BE already present) adds **AC**, which does not directly involve B or E. This action is unexplained by current observations.  

**Trajectory Evidence:**  
- **H13**:  
  - Step 4: K3 (BE, indirect) → **BE added** (confirmed).  
  - Step 6: K1 (AB, indirect) → **BD added** (confirmed).  
  - Step 1: K2 (CD, indirect) → **DE removed** (confirmed).  

**Conclusion:**  
Pressing a button modifies the map based on the **inspection pair’s pre-press relationship** (direct/indirect/disconnected). For **K3**, adding the inspection pair’s track (BE) when indirect is reliable. For **K2** and **K1**, actions involve adding/removing tracks connected to the inspection pair’s stations, but exceptions exist (e.g., K3 with direct relationship). Further data is needed to generalize these rules.
