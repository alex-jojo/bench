---
name: appointment-scheduling
description: |
  Manages mandatory onboarding appointment scheduling for new employees
---

# Appointment Scheduling

## Purpose
Schedules and confirms mandatory onboarding appointments as part of the initial work order setup.

## When to Use
When "a (Appointment)" is required for onboarding, ensuring all employees have a scheduled appointment.

## Inputs / Expected Context
- Employee attributes (cohort_training, cross_city_move, normally_remote, support_requested)
- Work order requiring onboarding sections

## Workflow
[reuse skill: appointment-scheduling | when: "a (Appointment)" is required | provides: mandatory scheduling]
1. Confirm "a (Appointment)" is required based on onboarding policy
2. Schedule the appointment with the employee's contact information
3. Record the appointment details in the work order system
4. Notify the employee of the scheduled appointment

## Verification
- Check the work order draft contains section "a"
- Confirm appointment details are recorded in the system

## Constraints / Guardrails
- Must be used whenever onboarding is initiated
- Cannot be skipped even if other sections are excluded
- Requires employee contact information to be available
