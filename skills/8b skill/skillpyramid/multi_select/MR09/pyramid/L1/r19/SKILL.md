---
name: multi-select-mr09-r19
description: |
  Skill: Provisional Setup Rule for Large Meetings with Remote Attendees (with breakout group handling)
---

### Skill: Provisional Setup Rule for Large Meetings with Remote Attendees  
**Applicability:** When `large_meeting` is true and `remote_attendees` is true.  
**Supported Rules:**  
- **Required devices on:** `a`, `b`, `d` (based on trajectory and task_success).  
- **Required devices off:** `f`, `y` (as they were turned off in the trajectory).  
- **Conditional adjustment:** Device `x` is off when `breakout_groups` is true.  

**Evidence:**  
- The trajectory turned `a` on (rewarded), `f` and `y` off (rewarded), and called `ready` with `a`, `b`, `d`, `x` on. Task success was false, indicating a missing or incorrect device state.  
- `remote_attendees` and `large_meeting` being true likely necessitated `a` (microphone/camera) and `b`, `d` (projector, speakers).  
- `f` and `y` were initially on but turned off, possibly due to `breakout_groups` being false (no breakout rooms) or `presentation` being false (no display).  

**Unresolved Alternatives:**  
- **Unconfirmed:** Whether `y` should remain on for remote attendees (trajectory turned it off, but task failure may imply this was incorrect).  
- **Excluded:** The possibility that `f` was required (e.g., for a large meeting) since it was turned off and the task failed.  
- **Untested:** If additional devices (e.g., `z`) were required but not addressed in the steps.  

**Note:** A single example cannot confirm a universal rule. Further evidence is needed to validate or refute the necessity of `y` or other devices.  

## Workflow  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: ensures device x is off]  
2. Check if `breakout_groups` is true. If yes, ensure device `x` is off.  
3. Turn `a` on (microphone/camera).  
4. Turn `b`, `d` on (projector, speakers).  
5. Turn `f`, `y` off (if not already off).  
6. Call `ready` when all required devices are in the correct state.  

## Verification  
- Confirm device `x` is off if `breakout_groups` is true.  
- Confirm `a`, `b`, `d` are on.  
- Confirm `f`, `y` are off.  
- No reward is earned for this action, as it corrects an initial incorrect state.  

## Constraints / Guardrails  
- Only applies when `large_meeting` and `remote_attendees` are true.  
- The `device-x-off-breakout-groups` rule takes precedence for device `x` when `breakout_groups` is true.  
- Assumes device `x` is part of the device catalog.  
- Does not affect other devices or attributes.
