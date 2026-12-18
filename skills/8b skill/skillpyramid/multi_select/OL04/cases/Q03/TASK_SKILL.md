# Onboarding Section Selection by Facts  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Select exactly the sections required by policy, no more no less, based on employee attributes and company rules.  
  
## Possible Strategies  
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements  
2. Add section d (Equipment handover) when company_equipment is true  
3. Exclude sections c (Training schedule) when cohort_training is false  
4. Never include sections e (Relocation support), f (Remote access), x (Referral award), or y (Anniversary benefit) as they lack policy linkage to the provided facts  
  
## Retrieved Lessons  
- Prioritize mandatory sections a and b in all cases  
- Link equipment handover (d) directly to company_equipment being true  
- Exclude training schedule (c) when cohort_training is false  
- Avoid sections with no policy justification (e, f, x, y)  
  
## Execution Checklist  
- Check if company_equipment is true → Add section d  
- Always add sections a and b  
- Verify cohort_training is false → Exclude section c  
- Confirm support_requested and normally_remote are false → Exclude sections e and f  
- Ensure no sections x or y are added  
  
## Cautions  
- Policy may differ from intuitive expectations  
- Avoid assuming requirements beyond the specified facts  
- Ensure no duplicates or missing sections  
- Follow the explicit policy linkage between facts and sections  
  
Current observations and environment feedback always override this skill.