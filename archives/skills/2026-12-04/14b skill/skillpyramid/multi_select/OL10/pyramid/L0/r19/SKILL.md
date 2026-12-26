---
name: multi-select-ol10-r19
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (from R19):**
- **Required sections** included: `a` (position/start date), `b` (contact info), `d` (handover method/date).  
- **Missing sections**: No evidence of sections for **relocation support** (despite `support_requested: true`) or **training details** (training_session/date in reference).  
- **Duplicate section `a`** caused invalid draft (task_success: false).  

**Established Rules:**  
1. **Section `a`** is required when `normally_remote: false` (employee works on-site).  
2. **Section `b`** is required for all onboarding letters (contact name/email always present).  
3. **Section `d`** is required if `handover_method` is specified (e.g., "courier delivery").  

**Unresolved Alternatives:**  
- **Section `c`** (relocation support) might be required when `support_requested: true`, but no evidence confirms this (R19 omitted it).  
- **Section `e`** (training details) may be conditionally required if `training_session` is provided, but this was untested in R19.  

**Excluded Possibilities:**  
- **Section `f`** (equipment issuance) is not required when `company_equipment: true` (R19 included no such section, but task failure suggests it was not needed).  

**Limitations:**  
A single episode cannot confirm always/never rules. For example, `support_requested: true` might sometimes require a relocation section, but R19’s failure does not prove it is **always** required. Alternative explanations (e.g., section `c` exists but was omitted due to user error) remain unresolved.  

**Actionable Insight:**  
Include sections `a`, `b`, and `d` for on-site roles with handover details. Test for relocation/training sections in future episodes where `support_requested: true` or `training_session` is present. Avoid duplicates by ensuring each section is written once.
