---
name: multi-select-ol09-r05
description: |
  Provisional Skill: Relocation Section Inclusion
---

### Provisional Skill: Relocation Section Inclusion

**Supported Rule**:  
When `cross_city_move` is **true** and `support_requested` is **true**, include **section e** (relocation details) in the onboarding letter. This is evidenced by trajectory **R05**, where both flags were true, and section e was correctly appended with `relocation_contact` and `relocation_deadline` fields.

**Excluded Possibility**:  
Sections unrelated to relocation (e.g., training, remote setup) are **not required** in this case. The draft omitted sections for cohort training (`cohort_training=false`) and remote work policies (`normally_remote=true`), which were not flagged as necessary here. However, this exclusion is specific to this instance and does not rule out their potential requirement under other flag combinations.

**Unresolved Alternatives**:  
- Whether **section d** (relocation support specifics) is required when `support_requested=true` remains untested.  
- Whether **section f** (remote work setup) is required when `normally_remote=true` is also untested.  
- The policy’s dependency on **at most two attributes** per section means other flag combinations (e.g., `company_equipment=true` with `cross_city_move=true`) could trigger additional sections not observed here.

**Caveat**:  
This rule applies only to the observed conditions in **R05**. A single example cannot establish universal requirements. Future tasks must validate section inclusion against all attribute permutations.
