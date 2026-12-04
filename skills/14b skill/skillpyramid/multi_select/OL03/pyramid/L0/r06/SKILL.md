---
name: multi-select-ol03-r06
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Observed Inclusions/Exclusions:**
- **Sections a, b, c, d, f** were rewarded (1 point) and likely required for all employees, as they contain core onboarding details (position, contact, training, handover, access slot). These sections are **always required** regardless of flags.
- **Section e (relocation details)** was included but **unrewarded (0 points)**. Since `cross_city_move` is **false**, this section is **never required**. Its presence in the draft caused the task to fail.
- **Section x (referral code)** was included but **unrewarded (0 points)**. The `benefit_name` field ("book voucher") exists in the reference data, suggesting **referral_code sections are never required** when a benefit is explicitly named.

**Untested Possibilities:**
- Whether `company_equipment` or `cohort_training` (both **true**) influence inclusion of other sections (e.g., equipment logistics or training confirmation). These flags were not directly tied to section inclusion in this case.
- Whether `normally_remote` (true) affects sections related to workspace setup or access slots (section f was rewarded, but its inclusion may still depend on other factors).

**Evidence-Ruled-Out Cases:**
- **Section e (relocation)** is excluded when `cross_city_move` is false. The draft’s inclusion of this section directly caused task failure.
- **Section x (referral code)** is excluded when `benefit_name` is present. Its inclusion was invalid in this case.

**Unresolved Alternatives:**
- The policy allows sections to depend on **at most two attributes**. No evidence here confirms dependencies beyond `cross_city_move` and `benefit_name`. Further testing is needed to determine if other flags (e.g., `support_requested`, `company_equipment`) influence section inclusion. 

**Trajectory ID:** R06  
**Key Observations:** Task failure due to invalid sections e and x; rewarded sections align with universal requirements.
