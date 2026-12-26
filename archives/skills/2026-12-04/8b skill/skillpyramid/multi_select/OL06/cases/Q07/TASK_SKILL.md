# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and policy rules, using field values from the work_order.reference.

## Possible Strategies
1. Always include sections a (Position & Start Date) and b (Contact Information) via core employee details
2. Include section d (Handover Details) when handover_method or handover_date are present
3. Include section e (Relocation Contact & Deadline) only if both cross_city_move and support_requested are true
4. Include section f (Access Slot) only if normally_remote is true
5. Exclude sections c (Training) and g (Benefit Name) when their corresponding flags are false

## Retrieved Lessons
- Sections a and b are always required (from onboarding-essential-sections)
- Section e requires both cross_city_move and support_requested to be true (from multi-select-ol06-r09)
- Section d is required when handover details are present (from multi-select-ol06-r15)
- Section f is required only when normally_remote is true (from multi-select-ol06-r09)

## Execution Checklist
1. Verify cross_city_move is true (current observation: true)
2. Check support_requested is false (current observation: false) - skip section e
3. Confirm normally_remote is false (current observation: false) - skip section f
4. Confirm handover_method is present ("desk pickup") - include section d
5. Write section a with position "Project Analyst" and start_date "2027-02-22"
6. Write section b with contact_name "Robin Hale" and contact_email "robin.hale@example.org"
7. Write section d with handover_method "desk pickup" and handover_date "2027-02-19"
8. Call submit() after all required sections are written

## Cautions
- Do not include section e when support_requested is false
- Section f should only be included if normally_remote is true
- Ensure all fields exactly match reference values
- No duplicate sections allowed in the final draft
- Current observation overrides all policy rules

Current observations and environment feedback always override this skill.