---
name: state-prediction-r05-h20
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules:**

- **K1 (AB):**  
  - *If AB is disconnected*, **add AB**.  
  - Observed in **Step 4** of trajectory H20: Before AB was disconnected, and pressing K1 added AB directly.  

- **K3 (BE):**  
  - *If BE is indirectly connected*, **add BE**.  
  - Observed in **Step 5** of trajectory H20: Before BE was indirectly connected (via A-C-E), and pressing K3 added BE to make it direct.  

- **K2 (CD):**  
  - *If CD is directly connected*, **remove CD**.  
  - Observed in **Step 1** of trajectory H20: Before CD was direct, and pressing K2 removed CD.  

**Unresolved Cases:**  
- **K2 (CD):** When CD is disconnected or indirectly connected, the edit target is unclear. In **Step 2** (CD disconnected), AE was removed; in **Step 8** (CD indirectly connected via C-E-D), BC was added. No consistent pattern for these states.  
- **K1 (AB):** When AB is directly connected (e.g., Step 6), the action (adding DE) lacks a clear rule.  
- **K3 (BE):** When BE is directly connected (e.g., Step 7), the action (removing BD) is unrelated to the inspection pair.  

**Evidence from Trajectory H20:**  
- Steps 4, 5, and 1 confirm the above rules.  
- Other steps suggest context-dependent edits, but insufficient data to generalize.  

**Conclusion:**  
Apply the supported rules for K1, K3, and K2 when the inspection pair is *disconnected* or *indirectly connected*. For unresolved cases, further observations are needed.
