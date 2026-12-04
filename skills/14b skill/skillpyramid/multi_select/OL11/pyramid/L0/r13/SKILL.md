---
name: multi-select-ol11-r13
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Confirmed by R13):**  
- **Section a** (position/start date) is always required.  
- **Section b** (contact details) is always required.  
- **Section c** (training info) is included when `cohort_training` is **true**.  
- **Section e** (relocation details) is included when both `cross_city_move` and `support_requested` are **true**.  
- **Section f** (access slot) is always required.  

**Excluded Possibilities (Evidence Rules Out):**  
- Sections related to **company_equipment** (e.g., equipment issuance) are **not included** when `company_equipment` is **false**.  

**Unresolved Alternatives (Untested):**  
- Whether `normally_remote` affects section inclusion (e.g., remote-work-specific sections).  
- Whether other combinations of flags (e.g., `cross_city_move` true but `support_requested` false) exclude section e.  
- Whether sections are required for attributes not tested here (e.g., `normally_remote` true but no remote-work section included).  

**Notes:**  
- This instance confirms rules for 5 sections, but single-episode data cannot establish universal "always" or "never" rules.  
- Alternative explanations (e.g., policy changes, missing sections) remain possible without additional evidence.  

---  
*Cite: R13 (task_success: true, sections a/b/c/e/f included with correct fields)*.
