---
name: multi-select-ol07-r02
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules from Evidence (R02):**  
- **Section d (Equipment handover)** is required when `company_equipment` is true (evidence: included and rewarded).  
- **Section e (Relocation support)** is required when `support_requested` is true (evidence: included and rewarded).  
- **Section f (Remote access)** is required when `normally_remote` is true (evidence: included and rewarded).  

**Untested Possibilities:**  
- **Sections a (Appointment), x (Referral award), y (Anniversary benefit)** were added in this case but lack direct fact-based justification (e.g., no policy link to `cohort_training`, `cross_city_move`, or other attributes). Their inclusion may depend on unstated rules or contextual factors not captured in the provided facts.  

**Excluded Alternatives:**  
- **Sections b (Onboarding contact), c (Training schedule)** were not tested in this trajectory. No evidence rules them out, but their applicability remains unresolved.  

**Key Constraints:**  
- A single example (R02) cannot establish universal rules (e.g., "always include x" or "never include y").  
- Section inclusion must align with the policy’s dependency on 0–2 facts, not just semantic matching (e.g., "relocation support" ≠ `support_requested`).  

**Unresolved Cases:**  
- The inclusion of **a, x, y** in R02 suggests potential hidden dependencies or training data patterns, but these cannot be generalized without further evidence. Alternative explanations (e.g., policy exceptions, contextual overrides) must be preserved.
