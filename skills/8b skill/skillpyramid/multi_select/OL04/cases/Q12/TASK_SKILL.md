# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to relocation and remote work, following the company's fixed policy linking facts to sections.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section e (Relocation support) if support_requested is true
3. Add section f (Remote access) if normally_remote is true
4. Exclude sections c (Training schedule) and d (Equipment handover) when their respective conditions (cohort_training and company_equipment) are false
5. Never include sections x (Referral award) or y (Anniversary benefit) as they lack policy linkage to the provided facts

## Retrieved Lessons
- Prioritize relocation/remotely-related sections when attributes are true
- Always include foundational sections a and b
- Exclude sections c and d only when their conditions are explicitly false
- Maintain strict policy linkage between facts and sections

## Execution Checklist
- Always add section a (Appointment) first
- Immediately add section b (Onboarding contact) after a
- Add section e (Relocation support) if support_requested is true
- Add section f (Remote access) if normally_remote is true
- Exclude sections c and d only when cohort_training or company_equipment is false
- Never add sections x or y under any circumstances

## Cautions
- Do not assume requirements from section names alone
- Verify policy dependencies between facts and sections
- Exclude sections c and d only when their conditions are explicitly false
- Maintain the required order of section addition as per policy
- Current observations and environment feedback always override this skill