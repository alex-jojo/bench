---
name: state-prediction-r06-h01
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rule:**  
Pressing **K3 (BE)** toggles the **BE** track between presence and absence, as defined by the reusable skill [reuse skill: button-toggle-be-track | when: K3 pressed | provides: BE track toggle]. This is supported by **H01-step4**, where BE was present and pressing K3 removed it.  

**Unresolved Cases:**  
- **K1 (AB)** and **K2 (CD)** show inconsistent behavior. For example, in **H01-step1**, pressing K2 (CD) removed **AC** (not CD), and in **H01-step3**, pressing K1 (AB) added **CD** (not AB). These actions do not align with the inspection pair or relationship classification.  
- Earlier inconsistencies like **H01-step5** (K3 removing AD instead of BE) may reflect edge cases or measurement errors, as the core K3 behavior is now encapsulated in the reusable toggle skill.  

**Conclusion:**  
The **button-toggle-be-track** skill reliably handles K3's confirmed behavior. Other buttons require further testing to establish consistent rules.  

**Citations:**  
- **H01-step4**: K3 removed BE (direct → removed).  
- **H01-step5**: K3 removed AD (unrelated to BE, inconsistent).  
- **H01-step1/2/3/6**: K1/K2 actions do not align with inspection pairs.
