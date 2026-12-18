---
name: state-prediction-r05-h18
description: |
  Skill: Button Effect Based on Pre-Press Relationship
---

### Skill: Button Effect Based on Pre-Press Relationship

**Supported Rules:**  
- **K1 (AB):**  
  - **Indirect (before press):** Pressing K1 removes a track connected to A or B (e.g., AC in step 2).  
  - **Disconnected (before press):** Pressing K1 adds a track (e.g., AB in step 4).  

- **K2 (CD):**  
  - **Indirect (before press):** Pressing K2 adds a track (e.g., BC in step 1).  
  - **Disconnected (before press):** Pressing K2 removes a track (e.g., AE in step 3).  

- **K3 (BE):**  
  - **Disconnected (before press):** Pressing K3 adds a track (e.g., CE in step 5).  

**Applicability:**  
The button's effect depends on the **pre-press relationship** between its inspection pair stations:  
- **Direct:** The button adds/removes a track to/from the pair (e.g., if AB were directly connected, K1 might toggle AB).  
- **Indirect:** The button modifies a connected track (e.g., adding BC to connect C to B).  
- **Disconnected:** The button modifies a non-connected track (e.g., removing AE to disconnect C from D).  

**Unresolved Cases:**  
- **Direct Relationship:** No evidence in the trajectory to confirm how K1, K2, or K3 behave when the pair is directly connected.  
- **Rule Ambiguity:** The exact track modified by a button press depends on unobserved rules (e.g., why K2 added BC in step 1).  

**Evidence from Trajectory H18:**  
- **Step 1 (K2, CD):** Indirect → added BC.  
- **Step 3 (K2, CD):** Disconnected → removed AE.  
- **Step 5 (K3, BE):** Disconnected → added CE.  

This skill highlights that the button's action is context-dependent, with the pre-press relationship determining the edit's target track. However, the exact mapping between relationships and track modifications remains unresolved without explicit rules.
