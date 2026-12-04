---
name: multi-select-ol07-r15
description: |
  Provisional Skill: Relocation Section Inclusion Based on Cross-City Move
---

### Provisional Skill: Relocation Section Inclusion Based on Cross-City Move

**Observations from Trajectory R15**  
- The employee had `cross_city_move: true` and `normally_remote: true`.  
- Sections **e** (relocation contact and deadline) and **f** (access slot) were included in the final draft.  
- Sections unrelated to relocation (e.g., training, equipment) were omitted despite their presence in the reference data.  

**Supported Rules**  
1. **Relocation Section (e)** is required when `cross_city_move: true`.  
   - Evidence: Section e was included in R15, where `cross_city_move: true`.  
2. **Access Slot Section (f)** is required when `normally_remote: true`.  
   - Evidence: Section f was included in R15, where `normally_remote: true`.  

**Untested Possibilities**  
- Whether `support_requested: true` would trigger additional sections (e.g., relocation support details).  
- Whether `company_equipment: true` would require a separate equipment section.  

**Excluded Alternatives**  
- Sections for cohort training (d) or company equipment (c) were not included, as their corresponding flags (`cohort_training: false`, `company_equipment: false`) were false.  

**Unresolved Cases**  
- The policy does not clarify if `normally_remote: true` alone necessitates section f, or if other factors (e.g., access_slot presence in reference) also play a role.  
- No evidence confirms whether sections a/b are always required (they were included here but may depend on other attributes).  

**Conclusion**  
In this instance, `cross_city_move: true` and `normally_remote: true` directly dictated the inclusion of sections e and f. Other sections were excluded based on false flags. Further data is needed to confirm these rules as universal.
