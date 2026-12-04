---
name: multi-select-ol02-r13
description: |
  Provisional Skill: Relocation Support Section Inclusion
---

### Provisional Skill: Relocation Support Section Inclusion

**Observations from trajectory R13**  
- When `cross_city_move` is **true** and `support_requested` is **true**, the relocation support section (**e**) is included in the draft. This section contains fields `relocation_contact` and `relocation_deadline` from the reference data.  
- Sections **a**, **b**, and **d** are included regardless of attribute values, likely as standard onboarding components (position/start date, contact info, handover details).  

**Evidence for Inclusion**  
- The successful draft in R13 explicitly includes section **e** when both `cross_city_move` and `support_requested` are true. This suggests a conditional rule: **section e is required if both attributes are true**.  

**Evidence for Exclusion**  
- No section corresponds to `company_equipment` (true in R13), indicating that this attribute may not trigger any section in the current policy.  
- `normally_remote` (false in R13) does not appear to influence section inclusion in this case.  

**Unresolved Alternatives**  
- The policy allows sections to depend on **at most two attributes**. While the correlation between `cross_city_move` and `support_requested` and section **e** is strong, this single example cannot confirm it as an **always** rule. Other attributes (e.g., `training_session` or `benefit_name`) might also influence section inclusion but are not tested here.  
- Sections **a**, **b**, and **d** may be required unconditionally, but this remains unproven without comparing failures or other episodes.  

**Conclusion**  
Include section **e** when both `cross_city_move` and `support_requested` are true. Preserve alternatives for other attributes and sections.
