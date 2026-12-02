---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy

This company uses one fixed policy for including sections. Decide whether each catalog section belongs in the letter. The reference sheet supplies values for all sections, including those that do not apply. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

- **Always include**: sections a (position/start_date), b (contact info), and c (training details) regardless of flags.
- **Include section e (relocation_contact/relocation_deadline)** when support_requested is true, overriding cross_city_move status.
- **Exclude section d (handover_method)** when support_requested is false even if cross_city_move is true.
- **Include section f (access_slot)** only when cross_city_move is true and start_date is explicitly provided (2027-09-06).
- **Prevent duplicate sections**: check draft state before writing any section.
- **Section applicability**: evaluate all attribute combinations, not just individual flags. Sections are required based on all applicable attributes.

