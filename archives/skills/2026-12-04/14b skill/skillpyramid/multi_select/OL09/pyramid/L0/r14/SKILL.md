---
name: multi-select-ol09-r14
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules:**
- **Section `a` (position and start date)** is required regardless of attributes.  
  *Evidence:* Included in successful draft (R14) and no conflicting observations.  
- **Section `b` (contact details)** is required regardless of attributes.  
  *Evidence:* Included in successful draft (R14) and no conflicting observations.  
- **Section `d` (handover method and date)** is required **when** `company_equipment` is **true**.  
  *Evidence:* In R14, `company_equipment: true` and section `d` was included. No evidence contradicts this rule.  

**Untested Possibilities:**  
- Whether `section d` is also required when `cross_city_move` is true (not tested in R14).  
- Whether `support_requested` or `normally_remote` affect inclusion of other sections (no evidence in R14).  

**Excluded Possibilities:**  
- `company_equipment: false` does **not** require section `d` (evidence from R14: `company_equipment: true` triggers it, but no data for the inverse).  
- Sections `c`, `e`, or others are **not** required in this case (R14’s success depends only on `a`, `b`, and `d`).  

**Alternative Explanations:**  
- Section `d` might depend on both `company_equipment` **and** `cross_city_move`, but R14’s `cross_city_move: false` leaves this unresolved.  
- Sections `a` and `b` might depend on other attributes (e.g., `normally_remote`), but no evidence in R14 contradicts their universal inclusion.  

**Summary:**  
Include **sections `a` and `b` always**, and **section `d` when `company_equipment` is true**. Avoid untested assumptions about other attributes.
