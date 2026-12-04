---
name: multi-select-ol04-r17
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R17):**  
- **Section a** (position, start_date) is always required.  
- **Section b** (contact info) is always required.  
- **Section c** (training details) is required when `cohort_training` is **true**.  
- **Section d** (handover method/date) is required when `company_equipment` is **true**.  
- **Section f** (access slot) is required when `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- No evidence here for sections tied to `cross_city_move` or `support_requested`. These attributes are **false** in this case, but their impact on section inclusion remains untested.  
- The policy allows up to two attribute dependencies per section; this example does not confirm or refute such combinations.  

**Excluded Possibilities:**  
- No evidence supports sections being excluded based on `cross_city_move` or `support_requested` in this case.  

**Limitations:**  
A single example cannot establish universal rules. For instance, whether `company_equipment` alone triggers section d, or if other attributes (e.g., `normally_remote`) might also influence it, remains unresolved.
