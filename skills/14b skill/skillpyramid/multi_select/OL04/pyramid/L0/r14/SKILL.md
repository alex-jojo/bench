---
name: multi-select-ol04-r14
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules from Observations (R14):**  
1. **Appointment (a)** is always required for onboarding tasks, as it was added first and rewarded.  
2. **Equipment handover (d)** is included even when `company_equipment` is false (no equipment issued), suggesting it may be a mandatory step regardless of equipment status.  
3. **Anniversary benefit (y)** was accepted despite no explicit mention of anniversaries in the request, indicating it may be tied to other unobserved conditions (e.g., tenure, role type).  

**Excluded Alternatives (Evidence Rules Out):**  
- **Relocation support (e)** was not added, even though `support_requested` is true. This suggests the policy does not require section e for relocation support requests in this context.  
- **Training schedule (c)** was not added, despite `cohort_training` being true. This implies the policy may not universally link cohort training to section c.  

**Untested Possibilities (Unresolved Cases):**  
- Whether **Remote access (f)** is required when `normally_remote` is true (employee works remotely).  
- Whether **Referral award (x)** is ever triggered by any combination of facts.  
- The role of **Anniversary benefit (y)** in scenarios without anniversary-related triggers.  

**Applicability:**  
This skill applies to onboarding workflows where `cohort_training` is true, `support_requested` is true, and `company_equipment` is false. It does not generalize beyond the observed conditions.  

**Citations:**  
- Trajectory R14: Sections `a`, `d`, and `y` were rewarded and submitted successfully.  
- Policy: Sections are not strictly tied to fact names (e.g., `support_requested` ≠ section `e`).
