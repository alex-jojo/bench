---
name: state-prediction-r10-h08
description: |
  **Skill: Button Actions Based on Inspection Pair Relationships**
---

**Skill: Button Actions Based on Inspection Pair Relationships**

**Supported Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected (no direct/indirect route), add AB.*  
  - *If A and B are directly connected, remove a track incident to A (e.g., AE).*  
  *(Observed in H08: Step 3 added AB when disconnected; Step 6 removed AE when AB was direct.)*

- **K2 (CD):**  
  - *If C and D are directly connected, remove CD.*  
  - *If C and D are disconnected, add a track incident to C (e.g., BC).*  
  *(Observed in H08: Step 1 removed CD when direct; Step 5 added BC when disconnected.)*

- **K3 (BE):**  
  - *If B and E are disconnected, remove a track incident to A (e.g., AD).*  
  - *If B and E are indirectly connected (via A), add BE.*  
  *(Observed in H08: Step 2 removed AD when disconnected; Step 4 added BE when indirect.)*

**Applicability:**  
These rules apply to the specific trajectory H08. The actions align with toggling the inspection pair’s track (add/remove) based on the pre-press relationship (direct/indirect/disconnected), though some edits target non-inspection-pair tracks (e.g., K2 adding BC instead of CD when disconnected).  

**Unresolved Cases:**  
- Whether K2’s "add BC" is specific to this state or a general rule for disconnected CD.  
- Whether K3’s removal of AD (non-inspection-pair track) when BE is disconnected is a one-off or part of a broader pattern.  

**Evidence Sources:**  
- **H08:** Steps 1–7 show consistent edits tied to inspection pair relationships, confirming the above rules for this instance.
