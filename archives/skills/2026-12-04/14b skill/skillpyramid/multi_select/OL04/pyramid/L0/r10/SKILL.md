---
name: multi-select-ol04-r10
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules (Evidence from R10):**
1. **Sections a, b, c, e, f are required when:**  
   - `cohort_training` is true (section c included for TR-9557 training).  
   - `cross_city_move` is true (section e included for relocation details).  
   - `normally_remote` is true (section f included for access slot).  
   - Standard sections a (position/start date) and b (contact info) are always required.  

2. **Section x (referral_code) is not required** when no flag explicitly ties it to the employee’s conditions (e.g., no "referral" flag in the work order). The attempt to include it in R10 earned 0 reward, confirming its exclusion.

**Unresolved Alternatives:**  
- The policy allows sections to depend on "at most two" attributes. No evidence yet confirms if sections like e or f depend on combinations (e.g., `cross_city_move` + `support_requested`).  
- The role of `company_equipment` (false here) and `support_requested` (true here) in section inclusion remains untested in this case.

**Excluded Possibilities:**  
- Section x is **ruled out** for inclusion in this context due to lack of supporting flags.  
- Duplicate sections or incorrect field values (e.g., mismatched dates) are invalid, as seen in R10’s failed submission.  

**Applicability:**  
Use sections a, b, c, e, f when the work order includes `cohort_training`, `cross_city_move`, and `normally_remote`. Exclude section x unless a "referral" flag is explicitly present.
