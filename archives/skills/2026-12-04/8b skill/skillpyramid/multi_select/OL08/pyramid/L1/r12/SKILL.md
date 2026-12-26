---
name: multi-select-ol08-r12
description: |
  Includes mandatory sections and conditionally adds attribute-based sections
---

# Provisional Skill: Section Inclusion Based on Attributes  
**Established:**  
- [reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]  
- Sections **c** (Training Session, Date): Required due to `cohort_training: true`.  
- Section **e** (Relocation Contact, Deadline): Required due to `cross_city_move: true` (even though `support_requested: false`, relocation details are still mandatory for cross-city moves).  

**Ruled Out:**  
- Section **f** (Access Slot) was incorrectly filled with a wrong date (`2028-07-17` instead of `2027-12-06`). This invalidates the inclusion of this section under the current conditions. The error suggests that **access_slot** is not required unless tied to `normally_remote: true` (which is false here) or other unresolved criteria.  

**Unresolved Alternatives:**  
- Section **d** (Handover Method, Date): Not included in the draft. The reference provides `handover_method` and `handover_date`, but these were omitted. This may indicate a policy gap or an untested condition (e.g., only required for cross-city moves, but `cross_city_move: true` already triggered section **e**).  

**Citation:**  
- Trajectory **R12** shows sections **c** and **e** were validated (rewarded steps), while **f** failed due to incorrect data. The absence of **d** and the incorrect **f** suggest unresolved rules for sections tied to handover or access slots.  

**Conclusion:**  
The skill supports including sections based on explicit attributes (e.g., `cohort_training`, `cross_city_move`), but the inclusion of sections like **f** or **d** remains untested. The evidence rules out **f** under current conditions but does not confirm its requirements.
