---
name: multi-select-mr05-r07
description: |
  Provisional Skill for Instance R07 with shared lighting/occupancy delegation
---

### Provisional Skill for Instance R07

**Supported Rules**  
When `large_meeting` is **true**, `remote_attendees` is **true**, and `presentation` is **true**, the required devices include:  
- **Projector** (`c`)  
- **Video conferencing terminal** (`d`)  
- [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: Core lighting/occupancy setup]

**Evidence**  
- Trajectory R07 confirms success with these devices enabled under the conditions:  
  - `large_meeting = true` (explicitly stated in the request)  
  - `remote_attendees = true` (explicitly stated)  
  - `presentation = true` (explicitly stated)  
  - `training = false` (explicitly stated)  
  - `breakout_groups = false` (explicitly stated)  

**Unresolved Alternatives**  
- The policy does not confirm whether `door occupancy sign` (`b`) or `main lighting` (`a`) are required in scenarios with `large_meeting = true` but `remote_attendees = false`.  
- No evidence rules out the possibility that `shared whiteboard link` (`f`) or `background music` (`x`) might be required in similar contexts.  

**Applicability**  
This rule applies to the specific combination of attributes observed in R07. Other scenarios (e.g., `training = true`, `breakout_groups = true`) may require different device configurations, but this instance does not test them.  

**Citations**  
- Trajectory R07: Enabled `c`, `d` and succeeded under the stated conditions.  
- Outcome: `task_success = true` with the final on-list containing exactly these devices (a, b, c, d).

# Provisional Skill for Instance R07

## Purpose
Configure devices for a large meeting with remote attendees and a presentation, delegating core lighting/occupancy setup to a shared skill.

## When to Use
Triggered when the initial request specifies:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `presentation = true`  

## Inputs / Expected Context
- Observation of `large_meeting = true`, `remote_attendees = true`, and `presentation = true` in the initial request  
- No explicit override for lighting/occupancy requirements  

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: Core lighting/occupancy setup]  
2. Enable device `c` (Projector)  
3. Enable device `d` (Video conferencing terminal)  

## Verification
- Devices `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `d` (Video conferencing terminal) must be present in the final on-list  
- Task success depends on these devices being included when `large_meeting = true`  

## Constraints / Guardrails
- Only applies when `large_meeting = true`, `remote_attendees = true`, and `presentation = true`  
- Does not consider other attributes (training, breakout_groups, etc.)  
- Cannot be used as standalone solution for complex meetings with additional requirements  

## Output
Devices `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `d` (Video conferencing terminal) enabled for large meetings with remote attendees and presentations
