---
name: multi-select-mr01-r18
description: |
  Configures room devices for training sessions with breakout groups requiring foundational lighting, door sign, and lectern amplification
---

## Purpose
Configures room devices for training sessions with breakout groups requiring foundational lighting, door sign, and lectern amplification.

## When to Use
- Training sessions with breakout groups
- No presentation required
- All attendees in-person
- Small group size

## Inputs / Expected Context
- Training flag set to true
- Breakout_groups flag set to true
- Presentation flag set to false
- Remote_attendees flag set to false
- Large_meeting flag set to false

## Workflow
[reuse skill: main-lighting | when: training session | provides: foundational lighting]  
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
Enable device 'b' (Door occupancy sign)  

## Verification
Confirm 'a' (Main lighting) is present in the on-list via the reused skill, then verify 'b' and 'e' (Lectern amplification) are enabled through the lectern-amplification-for-training skill before proceeding.

## Constraints / Guardrails
- Requires all specified flags to be true for applicability
- Main lighting is mandatory through skill reuse
- Lectern amplification is mandatory through skill reuse for training sessions
- Cannot substitute foundational lighting or audio support with alternative methods

## Output
Room configuration with foundational lighting, door occupancy sign, and lectern amplification for training sessions with breakout groups
