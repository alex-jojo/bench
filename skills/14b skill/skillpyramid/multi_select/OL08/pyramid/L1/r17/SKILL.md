---
name: multi-select-ol08-r17
description: |
  Provisional Skill for Onboarding Letter Section Inclusion using flag evaluation
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (R17):**  
- Delegates to [reuse skill: evaluate-flags-for-section-inclusion | when: evaluating work order flags for section inclusion | provides: list of required sections]

**Unresolved Alternatives:**  
- The absence of sections related to `cross_city_move` or `support_requested` (both **false** here) does not confirm they are **never required**—other episodes might require them under different flag combinations.  
- The role of `normally_remote` (true here) in section inclusion remains untested, as no evidence links it to any section in this case.  

**Evidence-Based Inclusion/Exclusion:**  
- **Included:** Sections a, b, c, d, f (all fields matched reference data).  
- **Excluded:** No sections related to relocation support or cross-city move (flags false here).  
- **Untested Possibilities:** Sections for remote work setup or relocation support may be required in episodes where `normally_remote` or `support_requested` are **true**.  

**Note:** A single episode cannot confirm universal rules. For example, section c might be required only when `cohort_training` is true, but this must be validated across other episodes.
