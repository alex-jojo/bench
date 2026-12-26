---
name: multi-select-ol04-r04
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Equipment Handover (d)** is required when `company_equipment` is true.  
   - Evidence: Reward of 1 when added in step 4 (trajectory ID R04).  
2. **Relocation Support (e)** is required when `support_requested` is true.  
   - Evidence: Included in the draft (step 5), though reward was 0, suggesting it may be required but not uniquely confirmed by this example.  

**Excluded Possibilities:**  
- **Referral Award (x)** and **Anniversary Benefit (y)** are not required in this case.  
  - Evidence: Added in steps 6 and 7, but no reward was given, and the task failed, implying these sections are irrelevant here.  

**Unresolved Alternatives:**  
- **Appointment (a)** and **Onboarding Contact (b)** may or may not be required.  
  - Observation: `a` was rewarded (step 1), but `b` had no reward (step 2). No definitive rule is established for these sections.  
- **Remote Access (f)** is not addressed in this example.  
  - `normally_remote` is true, but no evidence confirms whether `f` is required.  

**Policy Note:**  
A single example (R04) cannot establish universal rules. Sections like `d` and `e` are strongly supported by facts, but others (e.g., `a`, `b`, `x`, `y`) require further testing. The failure to submit a correct set suggests that redundant or irrelevant sections (e.g., `x`, `y`) must be avoided.
