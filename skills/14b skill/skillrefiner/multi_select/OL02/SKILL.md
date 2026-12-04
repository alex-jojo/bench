---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. Section inclusion depends on both field presence in the work order and attribute evaluation. Sections are conditionally included based on specific attribute combinations, not universally required or excluded by single flags.

## Procedure

1. Always include sections a (position/start date) and b (contact info) in every onboarding letter.
2. Include section c (training details) only when cohort_training=true.
3. Include sections d (handover) and e (relocation) only when cross_city_move=true AND support_requested=true.
4. Include section f (access_slot) only when normally_remote=true AND access_slot field is present.
5. Omit equipment sections when company_equipment=true if no explicit equipment section exists in the catalog.
6. Before writing any section, explicitly verify that all its required attribute conditions are met using the policy's defined rules.
7. Ensure field values are directly copied from the work order without assumptions or modifications.