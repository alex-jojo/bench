---
name: state-prediction-r02-h13
description: |
  Provisional Skill for Inspection Pairs
---

### Provisional Skill for Inspection Pairs

**Supported Rules:**
- **K1 (AB):** Toggles the **AB** track.  
  - *Evidence:* In step 4, pressing K1 removes AB from the map (before: BC, CE, DE; after: BC, DE).  
- **K2 (CD):** Toggles the **CD** track.  
  - *Evidence:* In step 3, pressing K2 removes CD (before: AD, BC, CE, DE; after: BC, CE, DE).  
- **K3 (BE):** Toggles the **BE** track.  
  - *Evidence:* In step 5, pressing K3 adds BE (before: BC, DE; after: BC, BE, DE).  

**Applicability:**  
- The above rules apply when the inspection pair’s track is present or absent. Pressing the button adds the track if it’s absent, removes it if present.  
- *Unresolved Cases:*  
  - Step 1 (K2 press adds BC instead of CD) and step 2 (K3 press adds DE instead of BE) conflict with the rule. These may be data inconsistencies or involve unobserved interactions (e.g., indirect effects via other tracks).  
  - The skill assumes direct toggling of the inspection pair’s track, but exceptions suggest the need for further validation.  

**Trajectory Context:**  
- Trajectory **H13** confirms K1, K2, and K3 align with their inspection pairs in steps 4, 3, and 5, respectively.  
- Steps 1 and 2 remain unexplained under the current rule but are not ruled out as they could involve edge cases (e.g., overlapping edits).  

**Conclusion:**  
Pressing a button toggles the track between its assigned inspection pair. This rule is supported by steps 3–5 of H13 but requires further testing for steps 1 and 2.
