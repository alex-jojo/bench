---
name: multi-select-ol04-r09
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**
- **Section 'a' (Appointment)** is required when a new employee starts (observed in step 1, reward +1).  
- **Section 'b' (Onboarding contact)** is required for all new hires (observed in step 2, reward +1).  
- **Section 'd' (Equipment handover)** is required if `company_equipment` is true (observed in step 3, reward 0 but included correctly).  
- **Section 'e' (Relocation support)** is required if `support_requested` is true (observed in step 4, reward 0 but included correctly).  

**Untested Possibilities:**  
- **Section 'c' (Training schedule)** was not tested (never added). The policy requires it when `cohort_training` is true (explicitly stated in the request). Its absence likely caused task failure.  
- **Sections 'x' (Referral award)** and **'y' (Anniversary benefit)** were added but lack factual justification (no mention of referrals or anniversaries in the request). The rewards for these (+1 each) suggest they might be conditionally allowed, but their inclusion violates the policy’s requirement to base decisions strictly on the five facts.  

**Excluded Alternatives:**  
- **Sections unrelated to the five facts** (e.g., 'x', 'y') are excluded unless explicitly triggered by the request.  

**Unresolved Cases:**  
- The policy’s exact criteria for sections like 'c' (Training schedule) and 'f' (Remote access) are unclear. For example, `normally_remote` is false here, but 'f' was never tested.  

**Cited Trajectory IDs:**  
- R09: Task failed due to missing 'c' and adding 'x', 'y'.  

**Actionable Insight:**  
Always include 'c' when `cohort_training` is true. Avoid adding sections not directly tied to the five facts.
