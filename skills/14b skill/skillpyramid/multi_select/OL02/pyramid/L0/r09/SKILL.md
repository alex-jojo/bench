---
name: multi-select-ol02-r09
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Always Required Sections:**  
  - **Appointment (a)** and **Onboarding contact (b)** are always required, as they were added first and rewarded regardless of specific facts.  
  - **Equipment handover (d)** is included even when `company_equipment` is false, suggesting it is a mandatory formal step.  
  - **Remote access (f)** is added despite `normally_remote` being false, indicating it may be universally required for all new hires.  

- **Conditional Dependencies:**  
  - **Relocation support (e)** was **not** added despite `support_requested` being true. This suggests the policy may exclude it if `cross_city_move` is false (employee stays in the same city), even if support is requested.  
  - **Training schedule (c)** was **not** added despite `cohort_training` being true, implying it is not automatically triggered by this fact.  

**Unresolved Alternatives:**  
- **Referral award (x)** and **Anniversary benefit (y)** were added, but the initial request provided no direct evidence linking them to the facts. Their inclusion may reflect untested policy rules (e.g., automatic inclusion for all new hires) or contextual factors not captured in the provided facts.  

**Excluded Possibilities:**  
- Sections **c** (Training schedule) and **e** (Relocation support) were omitted, aligning with the evidence that `cross_city_move` is false and `normally_remote` is false, which may override their relevance.  

**Citations:**  
- Trajectory IDs: `R09`  
- Observations: Sections `a`, `b`, `d`, `f`, `x`, `y` were rewarded and submitted successfully, while `c` and `e` were excluded.  
- Policy Note: The policy does not require sections to match fact names directly; `x` and `y` may reflect fixed inclusions unrelated to the provided facts.  

This skill emphasizes universal mandatory steps and conditional exclusions, while preserving ambiguity around `x` and `y` due to insufficient evidence.
