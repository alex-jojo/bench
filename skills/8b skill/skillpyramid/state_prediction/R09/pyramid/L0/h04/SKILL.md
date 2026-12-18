---
name: state-prediction-r09-h04
description: |
  Skill: Button Press Effects Based on Pre-Press Relationships
---

### Skill: Button Press Effects Based on Pre-Press Relationships

**Supported Rules:**
- **K1 (AB):**  
  - **Disconnected** → Adds a track that connects the stations indirectly (e.g., removes AE to enable indirect AB via C or D).  
  - **Indirect** → Removes a track (e.g., AE) to simplify connectivity.  
  - **Direct** → No change (e.g., AB already exists).  

- **K2 (CD):**  
  - **Indirect** → Adds a track (e.g., BD) to create a direct connection between C and D via B.  
  - **Disconnected** → Removes a track (e.g., BD) to disconnect C and D.  

- **K3 (BE):**  
  - **Disconnected** → Adds a track (e.g., BE) to directly connect B and E.  
  - **Indirect** → Removes a track (e.g., BD) to disconnect B and E.  

**Applicability:**  
The button's edit depends on the pre-press relationship of its inspection pair. For example:  
- Pressing **K1** when AB is **disconnected** (e.g., step 3) removes AE to enable indirect AB via C.  
- Pressing **K2** when CD is **indirect** (e.g., step 1) adds BD to make CD direct.  

**Unresolved Cases:**  
- **K3** sometimes removes tracks (e.g., BD in step 2) even when BE is disconnected, suggesting edits may target non-inspection-pair tracks.  
- **K1** adds tracks indirectly (e.g., step 7) when AB is already direct, indicating edits may prioritize simplifying existing routes.  

**Evidence from Trajectory H04:**  
- Step 1: K2 (CD) adds BD (indirect → direct).  
- Step 3: K1 (AB) removes AE (disconnected → indirect).  
- Step 7: K3 (BE) adds BE (disconnected → direct).  

This skill highlights that button effects are context-dependent, leveraging pre-press relationships to determine whether tracks are added, removed, or left unchanged.
