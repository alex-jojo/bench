---
name: multi-select-ol07-r08
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusion Rules (from trajectory R08):**  
1. **Section "a"** (Position/Start Date) is **always required**.  
   - Evidence: Included in all successful steps (observed in draft).  
2. **Section "b"** (Contact Info) is **always required**.  
   - Evidence: Included in all successful steps (observed in draft).  
3. **Section "d"** (Handover Method/Date) is **always required**.  
   - Evidence: Included in all successful steps (observed in draft).  
4. **Section "f"** (Access Slot) is **required but must use the exact date from the work order**.  
   - Evidence: Incorrect date (`2028-07-17`) caused reward=0; correct value is `2027-07-26 14:00 UTC`.  

**Excluded Possibilities (evidence rules out):**  
- **Sections for company equipment** (flag `company_equipment=true`) or **relocation support** (flag `support_requested=false`) were **not included** in the draft.  
  - Contradiction: The policy requires sections to be included based on attributes, but no evidence confirms whether these sections are required.  
- **Sections for remote work setup** (`normally_remote=true`) or **referral/benefit details** were **not included**.  
  - Contradiction: No evidence confirms these are optional; absence may indicate missing rules.  

**Unresolved Alternatives (no evidence to confirm):**  
- Whether **company_equipment=true** requires a section about equipment issuance.  
- Whether **normally_remote=true** requires a section about remote work setup.  
- Whether **referral_code** or **benefit_name** fields belong to a required section.  

**Actionable Rule:**  
Include sections "a", "b", "d", and "f" (with exact date) **always**. Verify other sections (equipment, remote work, benefits) against the policy if attributes like `company_equipment`, `normally_remote`, or `referral_code` are present.  

**Cited Observations:**  
- Trajectory R08: Incorrect `access_slot` date caused reward=0 for section "f".  
- Final draft lacked sections for equipment, remote work, or benefits despite relevant flags being true.
