---
name: multi-select-ol12-r10
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Appointment (a)** is always required for new employees.  
- **Relocation support (e)** is included when `normally_remote` is true, even if `support_requested` is false.  
- **Referral award (x)** is included when `cohort_training` is true, despite no explicit mention of referrals in the request.  

**Observations:**  
- The trajectory added **a** (Appointment) first, which aligns with its universal applicability.  
- **e** (Relocation support) was added despite `support_requested` being false, but `normally_remote` was true. This suggests a policy dependency on remote work status, not relocation requests.  
- **x** (Referral award) was added when `cohort_training` was true, though the policy explicitly warns against assuming section requirements based on names. This may reflect an untested policy link between cohort training and referral awards.  

**Unresolved Alternatives:**  
- **x** (Referral award) might be required for all new hires, not just those in cohort training.  
- **e** (Relocation support) could be required for other reasons (e.g., equipment issuance or remote work), but this case does not rule out other triggers.  
- A single example cannot confirm if **x** is always required for cohort training or if it was a coincidence in this case.  

**Citations:**  
- Trajectory IDs: `R10`  
- Observations: `cohort_training` = true, `normally_remote` = true, `support_requested` = false.
