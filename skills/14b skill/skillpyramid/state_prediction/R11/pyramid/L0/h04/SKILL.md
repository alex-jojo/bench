---
name: state-prediction-r11-h04
description: |
  Provisional Skill for Button Actions in Trajectory H04
---

### Provisional Skill for Button Actions in Trajectory H04

**Rule Table Inference from Observations:**

1. **K1 (AB):**  
   - **Disconnected (A-B not connected):** Removes a track connected to **B** (e.g., BD in step 1).  
   - **Indirect (A-B connected via other stations):** Adds a track connecting **B** to another station (e.g., BE in step 4).  

2. **K3 (BE):**  
   - **Disconnected (B-E not connected):** Adds a track connecting **E** to another station (e.g., AE in step 2).  
   - **Direct (B-E already connected):** Adds a track connecting **A** to another station (e.g., AC in step 5).  

3. **K2 (CD):**  
   - **Disconnected (C-D not connected):** Adds a track connecting **D** to another station (e.g., DE in step 3).  

**Applicability:**  
- The button action targets tracks **related to one station in the inspection pair** (e.g., K1 targets B when AB is disconnected/indirect).  
- The **operation (add/remove)** depends on the **pre-press relationship** (disconnected/indirect/direct).  

**Unresolved Cases:**  
- No evidence for K2 when the relationship is direct or indirect.  
- K3's behavior when BE is indirect is untested (no step shows BE being indirectly connected).  

**Citations:**  
- Step 1 (H04): K1 (AB) disconnected → remove BD.  
- Step 2 (H04): K3 (BE) disconnected → add AE.  
- Step 3 (H04): K2 (CD) disconnected → add DE.  
- Step 4 (H04): K1 (AB) indirect → add BE.  
- Step 5 (H04): K3 (BE) direct → add AC.  

**Note:** This skill is provisional and based on observed edits in H04. Further data is needed to confirm general rules.
