---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Mandatory Section Rules:**
1. **Core sections** a (position/start_date), b (contact details), and f (access_slot) are required if their corresponding fields are present in the work_order, regardless of other attributes.
2. **Conditional sections:**
   - Section c (training details) is required if `cohort_training=true`.
   - Section d (handover method/date) is required if `company_equipment=true`.
   - Section e (relocation details) is required **only if both** `cross_city_move=true` **and** `support_requested=true`.
3. **Validation requirements:**
   - Before writing any section, verify all attribute dependencies match the policy rules.
   - Fields must be copied verbatim from the work_order without modification.
   - Prevent duplicate sections by checking the draft before appending.

**Failure Prevention:**
- Sections must not be included based on single attribute triggers (e.g., section e requires both cross_city_move and support_requested).
- Duplicate sections are explicitly disallowed.
- Field values must be directly copied from the work_order reference data.