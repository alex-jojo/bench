## Onboarding letter

### Applicability rules
- Always include sections a (position/start_date) and b (contact details)
- Include section c (training) only when cohort_training is true
- Include section d (handover) only when cross_city_move is true
- Include section e (relocation) only when cross_city_move AND support_requested are both true
- Include section f (access slot) only when normally_remote OR company_equipment is true
- Never include sections not explicitly tied to the five attributes
- Prevent duplicate sections by checking draft before writing

### Procedure
1. Write sections a and b unconditionally
2. For conditional sections, verify attribute combinations
3. Check draft for existing sections before appending
4. Use exact field values from work order
5. Submit only when all required sections are correctly included