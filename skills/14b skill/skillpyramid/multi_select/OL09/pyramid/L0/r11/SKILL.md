---
name: multi-select-ol09-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- Add **"Appointment" (a)** when a start date is specified (e.g., "starts on 2027-08-09").  
- Add **"Training schedule" (c)** if **cohort_training** is true (employee attends cohort training).  
- Add **"Equipment handover" (d)** if **company_equipment** is true (equipment is issued).  
- **Relocation support (e)** is **not required** if **support_requested** is false, despite **cross_city_move** being true.  
- **"Anniversary benefit" (y)** and **"Referral award" (x)** are **not required** unless explicitly triggered by facts not present here (e.g., no mention of anniversaries or referrals).  

**Evidence from Trajectory (R11):**  
- **"Appointment" (a)** was rewarded (step 1), confirming its inclusion for a start date.  
- **"Relocation support" (e)** was added but **not rewarded**, indicating it is **not required** when **support_requested** is false.  
- **"Anniversary benefit" (y)** was rewarded (step 3), suggesting it may be tied to **normally_remote** being true, but this is **unconfirmed** due to lack of explicit policy linkage.  
- **"Referral award" (x)** was not rewarded (step 4), confirming it is irrelevant here.  

**Unresolved Alternatives:**  
- The policy may require **"Training schedule" (c)** and **"Equipment handover" (d)** based on their respective facts (cohort_training and company_equipment), but these were **not tested** in the trajectory.  
- **"Remote access" (f)** is untested but may be relevant to **normally_remote** being true.  

**Conclusion:**  
The correct draft should include **a, c, d** (based on confirmed facts). **e, y, x** are either unrequired or untested. The failure in R11 stemmed from including **e** (unsupported by **support_requested**) and **y/x** (unrelated to the request).
