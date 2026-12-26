---
name: state-prediction-r01-h06
description: |
  Skill: Button Press Effects on Track Map with Reuse
---

### Skill: Button Press Effects on Track Map with Reuse

**Supported Rules:**
- **K1 (AB):**  
  - When pressed, [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track]  
  - Observed behavior in step 2 shows removal of AB when present, and step 4 shows addition of AE when AB is absent. This deviation from strict inspection pair toggling may reflect untested rules or errors in trajectory data.  

- **K2 (CD):**  
  - When pressed, [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track]  
  - Observed behavior in steps 3–5 shows addition of BC and AD when CD is absent, which deviates from the inspection pair. This inconsistency requires further testing.  

- **K3 (BE):**  
  - When pressed, [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track]  
  - Consistently removes BE if present (observed in step 1), aligning with inspection pair BE.  

**Applicability:**  
- K3 consistently uses the toggle-inspection-pair-track skill for BE.  
- K1 and K2 show deviations from the inspection pair behavior (adding AE, BC, AD), suggesting potential untested rules or errors.  

**Citations:**  
- **Step 1 (H06):** K3 removes BE (directly aligns with inspection pair BE).  
- **Step 2 (H06):** K1 removes AB (inspection pair AB).  
- **Steps 3–5 (H06):** K2 adds BC and AD, which are not part of the inspection pair CD.  

**Conclusion:**  
Pressing K3 removes BE if present. K1 and K2 show ambiguous behavior: K1 toggles AB and adds AE, while K2 adds BC/AD when CD is absent. These deviations from the inspection_pairs mapping require further testing, but the core toggle operation is now delegated to `toggle-inspection-pair-track`.
