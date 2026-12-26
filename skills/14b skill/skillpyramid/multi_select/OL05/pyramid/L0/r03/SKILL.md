---
name: multi-select-ol05-r03
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Mandatory Sections:**  
  - **Appointment (a):** Required for all new hires (observed in step 1 with reward).  
  - **Onboarding contact (b):** Required to establish initial contact (observed in step 2 with reward).  
  - **Training schedule (c):** Required if `cohort_training = true` (observed in step 3 with reward).  
  - **Equipment handover (d):** Required if `company_equipment = true` (observed in step 4 with reward).  

- **Conditional Exclusions:**  
  - **Relocation support (e):** Not required if `support_requested = false` (added in step 5 but no reward; evidence rules this out).  
  - **Remote access (f):** Not required if `normally_remote = false` (added in step 6 with reward, but this contradicts the fact; unresolved ambiguity in policy).  

- **Unrelated Sections:**  
  - **Referral award (x):** No evidence links this to the request (added in step 7 with reward; likely an error).  

**Unresolved Cases:**  
- The policy’s criteria for `remote access (f)` and `referral award (x)` are unclear. The reward for `f` suggests it might be conditionally required, but the fact `normally_remote = false` implies it should be excluded.  

**Cited Trajectory Evidence:**  
- Steps 1–4 (a, b, c, d) were rewarded, confirming their necessity.  
- Steps 5–7 (e, f, x) were added but only `f` received a reward, indicating partial alignment with policy.  
- Final submission failed due to inclusion of unrequired sections (e, x) or incorrect assumptions about `f`.  

**Actionable Insight:**  
Always verify sections against explicit facts and avoid adding sections (e.g., `x`) unless directly tied to the request. Treat `f` and `e` with caution based on `normally_remote` and `support_requested` values.
