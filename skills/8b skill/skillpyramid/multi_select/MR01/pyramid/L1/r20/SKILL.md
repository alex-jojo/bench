---
name: multi-select-mr01-r20
description: |
  Device Requirements for Meetings with Presentation and Remote Attendees, using shared lighting configuration
---

# Device Requirements for Meetings with Presentation and Remote Attendees

## Purpose
Configures room devices for meetings requiring presentation and remote participation, leveraging shared foundational lighting.

## When to Use
When a meeting includes presentation (true) and remote attendees (true), with no training or breakout groups.

## Inputs / Expected Context
- presentation: true
- remote_attendees: true
- training: false
- breakout_groups: false

## Workflow
[reuse skill: main-lighting | when: any meeting | provides: foundational lighting]
Enable device 'c' (Projector) when presentation is true (confirmed by trajectory step 2, reward 1).  
Enable device 'd' (Video conferencing terminal) when remote_attendees is true (confirmed by trajectory step 4, reward 1).  
Enable device 'b' (Door occupancy sign) as a venue policy requirement for all meetings.

## Verification
Confirm 'c' and 'd' are present in the on-list for presentation and remote participation.  
Verify 'a' (Main lighting) is active through the shared skill reference.

## Constraints / Guardrails
Mandatory inclusion of main lighting via shared skill. Cannot omit foundational devices.  
Only enables 'b' as a policy-driven requirement, not tied to specific attributes.

## Output
Configured room with projector, video conferencing, and foundational lighting for presentation with remote attendees.
