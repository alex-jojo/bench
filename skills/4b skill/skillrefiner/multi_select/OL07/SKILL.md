<full revised skill, placeholders intact>

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence and the following guardrails:
- Include section e (relocation details) when cross_city_move is true OR support_requested is true
- Include section d (handover_method, handover_date) when cross_city_move is true
- Include section f (access_slot, referral_code, benefit_name) when normally_remote is true
- Exclude sections not linked to any of the five attributes (cohort_training, company_equipment, support_requested, cross_city_move, normally_remote)
- Do NOT include duplicate sections (check section IDs before writing)
- Validate section inclusion by explicitly checking attribute conditions (e.g., cross_city_move: true requires section 'e', company_equipment: true requires section 'd')

## Procedure

Read the current task, apply the policy, and use the available tools to finish.