---
name: multi-select-ol05-r07
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules (from this instance):**  
- **Section e** (relocation contact and deadline) is included when `cross_city_move` and `support_requested` are both **true** (observed in trajectory R07).  
- **Section d** (handover method and date) is included when `company_equipment` is **true** (observed in trajectory R07).  
- **Sections a, b, f** (position/start date, contact info, access slot) are included regardless of attribute values, suggesting they are **always required**.  

**Unresolved Alternatives:**  
- The role of `cohort_training` (true in this case) and `normally_remote` (false here) in section inclusion is **untested**. For example, does `cohort_training` trigger a section for training details (not present in this draft)?  
- No evidence rules out that `company_equipment` might also require a separate section for equipment details (not observed here).  

**Caveats:**  
- A single example cannot confirm *always* or *never* rules. For instance, section d might also be required for other attributes (e.g., `normally_remote`).  
- The absence of sections for training or benefits (e.g., `referral_code`, `benefit_name`) suggests they may be conditionally included based on untested attributes.  

**Trajectory Evidence:**  
- Trajectory R07 (task_success: true) confirms inclusion of sections a, b, d, e, f under the observed attribute values.  
- No conflicting observations in this episode.  

**Next Steps:**  
Test scenarios where `cohort_training` is false or `normally_remote` is true to clarify their impact on section inclusion.
