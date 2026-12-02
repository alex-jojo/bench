---
name: multi-select-ol06-r06
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags with Reuse
---

### Provisional Skill: Section Inclusion Rules Based on Flags with Reuse  

**Supported Rules:**  
1. **[reuse skill: core-employee-details | when: employee details required | provides: position/start date and contact info]**  
   - This handles mandatory sections a (position & start date) and b (contact name & email) for all cases.  

2. **Sections c, d, e, f are conditionally required** when:  
   - `cohort_training` (true) → section c (training details).  
   - `cross_city_move` (true) → section e (relocation contact/deadline).  
   - `normally_remote` (true) → section f (access slot).  
   - `company_equipment` (true) → section d (handover details).  

**Unresolved Alternatives:**  
- The referral code (`referral_code`) is explicitly excluded due to a reward of 0 (evidence from step 7), confirming it is not required in this trajectory.  

**Evidence Cited:**  
- Trajectory ID R06: Section x’s reward of 0 confirms it was unnecessary.  
- All other sections (c–f) were rewarded 1, aligning with their attributes.  
- Task success was false due to the inclusion of section x, not other sections.  

**Applicability:**  
This rule set applies to cases where `cross_city_move` and `normally_remote` are true, but **does not generalize to all scenarios** (e.g., if `support_requested` is true, section x might be required).  

### Workflow  
[reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]  
1. Always include section "a" (Position & Start Date) with correct fields.  
2. Always include section "b" (Contact Information) with correct fields.  
3. Conditionally add sections c, d, e, f based on flag values:  
   - `cohort_training` → section c  
   - `company_equipment` → section d  
   - `cross_city_move` → section e  
   - `normally_remote` → section f  
4. Exclude section x (referral code) as it resulted in a reward of 0.  

### Verification  
Confirm:  
- Sections a and b are present with correct fields.  
- Sections c, d, e, f are included exactly when their conditions are met.  
- No duplicate sections are included.  
- Section x is absent.  

### Constraints / Guardrails  
- Sections a and b **must be included exactly once** in every onboarding letter.  
- Conditional sections (c, d, e, f) **must not be included** unless their flags are true.  
- Section x **must never be included** in this trajectory.  
- No duplicate sections allowed in the final draft.  

### Output  
A complete onboarding letter containing:  
- Section a (Position & Start Date) with position and start date fields.  
- Section b (Contact Information) with contact name and email fields.  
- Conditional sections c, d, e, f when their flags are true.
