---
name: multi-select-mr11-r05
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that **remote_attendees (true)** necessitates the **video conferencing terminal (d)**, and **training (true)** requires the **shared whiteboard link (f)**. The **breakout_groups (true)** are not directly tied to device requirements in the evidence, but the **door occupancy sign (b)** and **main lighting (a)** are enabled, likely due to fixed setup policies for training sessions.  

- **Included devices**:  
  - `d` (Video conferencing terminal): Required for remote attendees.  
  - `a` (Main lighting): Presumed fixed setup for training.  
  - `b` (Door occupancy sign): Likely part of fixed setup.  
  - `f` (Shared whiteboard link): Required for training sessions.  

- **Rules supported**:  
  - `remote_attendees → d` (confirmed by trajectory).  
  - `training → f` (confirmed by trajectory).  
  - `training → a` (assumed fixed setup, not explicitly tied to attributes).  

- **Rules ruled out**:  
  - `presentation → c` (presentation is false, so projector is unnecessary).  
  - `large_meeting → ...` (not applicable, as large_meeting is false).  

- **Unresolved alternatives**:  
  - `breakout_groups → ...` (no device directly tied to breakout groups in evidence).  
  - `a` (main lighting) may be required for training regardless of breakout groups.  

**Final on-list**: `["a", "b", "d", "f"]` (matches the successful outcome).

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: multi-select-mr11-r05 | when: remote_attendees=true and training=true | provides: d, f]

## Verification
- Confirm devices `d` and `f` are enabled when remote_attendees and training are true.
- Confirm devices `a`, `b`, `c`, and `e` are enabled when training, large_meeting, and breakout_groups are false.

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes or fixed setup policies.
- Do not override device requirements from the new skill without explicit conditions.

## Output
- Enabled devices: `a`, `b`, `c`, `d`, `e`, `f` based on context and policy.
