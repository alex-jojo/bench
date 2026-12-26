---
name: multi-select-ol02-r07
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules:**
- **Sections `a` (position/start date) and `b` (contact details)** are always required, regardless of flags.  
  *Evidence:* These sections were included in the successful draft (R07) and have no conditional dependencies in the policy.  

- **Section `d` (handover method/date)** is required when `cross_city_move` is **true**.  
  *Evidence:* In R07, `cross_city_move: true` correlated with the inclusion of section `d` (handover details).  

**Unresolved Alternatives:**  
- The policy allows up to two attributes to influence a section. Other attributes (e.g., `company_equipment`, `support_requested`) were not tested in this case and may interact with section inclusion in unobserved scenarios.  
- Section `d` might also depend on `company_equipment` (since equipment issuance could relate to handover logistics), but this is unconfirmed.  

**Excluded Possibilities:**  
- Sections not in the final draft (e.g., training details, relocation support) are not required here. The absence of `support_requested: true` and `normally_remote: false` likely excludes sections tied to those flags.  

**Limitation:**  
A single example cannot confirm always/never rules. Further testing is needed to validate these patterns across varying flag combinations.
