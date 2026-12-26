---
name: state-prediction-r10-h05
description: |
  Provisional Skill for Instance H05
---

### Provisional Skill for Instance H05

**Supported Rules:**
- **K2 (CD):**  
  - If the relationship between **C** and **D** is **direct** (track CD exists), pressing K2 **removes CD**.  
  - If the relationship is **indirect** (C and D are connected via other stations, e.g., B), pressing K2 **removes a track connected to D** (e.g., DE in step 3).  
  - *Evidence:* Step 2 (direct → remove CD), Step 3 (indirect → remove DE).  

- **K3 (BE):**  
  - If the relationship between **B** and **E** is **indirect** (no direct track, but connected via A), pressing K3 **adds BE**.  
  - If the relationship is **direct** (track BE exists), pressing K3 **adds a track connected to B** (e.g., AC in step 6).  
  - *Evidence:* Step 5 (indirect → add BE), Step 6 (direct → add AC).  

- **K1 (AB):**  
  - If the relationship between **A** and **B** is **indirect** (no direct track, but connected via E-D-B or E-D-C-B), pressing K1 **adds AB** (step 4) or a track connected to B (e.g., BD in step 1).  
  - If the relationship is **direct** (track AB exists), pressing K1 **removes a track connected to A** (e.g., AC in step 7).  
  - *Evidence:* Step 1 (indirect → add BD), Step 4 (indirect → add AB), Step 7 (direct → remove AC).  

**Unresolved Cases:**  
- K1's behavior when the relationship is **indirect** is inconsistent (adds AB in step 4, BD in step 1). This suggests the rule may depend on additional context (e.g., existing tracks).  
- K3's action when the relationship is **direct** (step 6) adds an unrelated track (AC), which lacks a clear pattern.  

**Conclusion:**  
The button actions align with the inspection pair's relationship (direct/indirect) but may involve secondary tracks for edits. Further data is needed to resolve ambiguities in K1 and K3's behavior.  

**Trajectory Evidence Cited:**  
- H05 Steps 2, 3 (K2), 5, 6 (K3), 1, 4, 7 (K1).
