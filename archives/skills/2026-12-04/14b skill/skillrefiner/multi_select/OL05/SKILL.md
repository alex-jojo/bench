---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Policy Rules:**
1. **Mandatory Sections:** Always include sections a (position/start date) and b (contact details) regardless of flag states.
2. **Conditional Section Inclusion:**
   - Section c (training details) is required if `cohort_training=true` **and** the work_order contains the required fields for section c.
   - Section d (equipment details) is required if `company_equipment=true` **and** the work_order contains the required fields for section d.
   - Section e (relocation details) is required if (`cross_city_move=true` **or** `support_requested=true`) **and** the work_order contains the required fields for section e.
   - Section f (remote work details) is required if `normally_remote=true` **and** the work_order contains the required fields for section f.
3. **Field Presence Check:** A section is included **only if** the work_order contains all required fields for that section. Attribute-based logic (e.g., flags) determines **eligibility**, but **field presence** is the final gatekeeper.
4. **Exclusion Rules:** If a flag suggests a section should be included (e.g., `company_equipment=true`), but the work_order lacks required fields, the section is explicitly excluded.
5. **Validation:** Before submission, explicitly evaluate all five attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`) against the catalog's conditional rules to ensure no required section is omitted based on attribute combinations.