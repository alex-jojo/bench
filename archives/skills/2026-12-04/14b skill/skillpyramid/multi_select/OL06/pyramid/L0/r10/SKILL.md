---
name: multi-select-ol06-r10
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section 'e' (Relocation Info)** is required when `cross_city_move` is **true** (observed in R10, confirmed by inclusion of relocation_contact and deadline).  
- **Section 'c' (Training Info)** is required when `cohort_training` is **true** (R10: training_session and date included).  
- **Section 'x' (Referral Code)** is **not required** when `support_requested` is **false** (R10: referral_code added but reward=0, indicating exclusion).  

**Unresolved Alternatives:**
- **Section 'a' (Position/Start Date)** and **'b' (Contact Info)** are always included regardless of flags (R10: included with reward=1).  
- **Section 'f' (Access Slot)** may depend on `normally_remote` (true in R10) but no evidence rules out its inclusion.  
- **Section 'd' (Equipment Info)** is excluded when `company_equipment` is **false** (R10: no equipment section added).  

**Excluded Possibilities:**
- **Section 'g' (Benefit Info)** is not required when `support_requested` is **false** (R10: benefit_name in reference but not added).  
- **Section 'h' (Relocation Support)** is excluded when `support_requested` is **false** (R10: no such section added).  

**Evidence:**  
- R10: Task failed due to inclusion of section 'x' (referral_code) when `support_requested` was **false**.  
- R10: Sections 'a', 'b', 'c', 'e', 'f' were rewarded (reward=1), confirming their inclusion rules.  

**Unresolved Cases:**  
- No evidence confirms whether `normally_remote` affects sections beyond 'f' (access_slot).  
- The policy for sections unrelated to flags (e.g., 'a', 'b') remains untested for exclusion.  

> Note: A single episode cannot confirm universal rules (e.g., "always include 'a'"). Alternative explanations (e.g., 'x' might be conditionally required) remain possible.
