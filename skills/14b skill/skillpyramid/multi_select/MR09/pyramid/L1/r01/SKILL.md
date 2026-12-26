---
name: multi-select-mr09-r01
description: |
  Provisional Skill for Instance R01 with reuse reference
---

### Provisional Skill for Instance R01 with reuse reference

**Supported Rules:**
- [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: Enable video conferencing terminal (d)]  
  *Evidence:* Enabled in R01, which had `remote_attendees: true`, and succeeded.  
- **Main lighting (a)** and **door occupancy sign (b)** are required when `large_meeting` is true.  
  *Evidence:* Enabled in R01, which had `large_meeting: true`, and succeeded.  

**Unresolved Alternatives:**  
- The policy may require additional devices (e.g., `c`, `e`, or `f`) in scenarios involving `presentation: true` or `training: true`, but these attributes were false in R01.  
- No evidence rules out the need for other devices (e.g., `x` or `y`) in this specific context.  

**Exclusions:**  
- Devices like `c` (Projector) or `e` (Lectern amplification) are not required here, as `presentation: false` and `training: false`.  

**Applicability:**  
This rule applies to scenarios with `large_meeting: true` and `remote_attendees: true`. Other attributes (e.g., `breakout_groups`, `training`) are not tested here and may alter requirements.  

**Citations:**  
- R01: Enabled `a`, `b`, `d` for `large_meeting: true` and `remote_attendees: true`, resulting in `task_success: true`.  
- No conflicting evidence from this episode.

## Purpose
Provisional configuration for large meetings with remote attendees, delegating video conferencing setup to shared atomic capability

## When to Use
When `large_meeting` is true and `remote_attendees` is true

## Inputs / Expected Context
- Observation of `large_meeting: true` and `remote_attendees: true`
- Access to device catalog with main lighting (a), door occupancy sign (b), and video conferencing terminal (d)

## Workflow
1. Check if `large_meeting` is true
2. If true, enable main lighting (a) and door occupancy sign (b)
3. Check if `remote_attendees` is true
4. If true, [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: Enable video conferencing terminal (d)]

## Verification
Confirm devices a, b, and d are enabled in the on-list when `large_meeting: true` and `remote_attendees: true`

## Constraints / Guardrails
- Only applicable when `large_meeting: true` and `remote_attendees: true`
- Requires explicit verification of all three devices in the final on-list
- Does not apply to small meetings or in-person only sessions

## Output
Room configured with main lighting (a), door occupancy sign (b), and video conferencing terminal (d) enabled for large meetings with remote attendees
