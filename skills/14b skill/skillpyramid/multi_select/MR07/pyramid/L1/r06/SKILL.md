---
name: multi-select-mr07-r06
description: |
  Provisional Skill for Device Setup with Lighting Delegation
---

### Provisional Skill for Device Setup

**Supported Rules (Based on Observations):**  
- **Projector (c)** and **Lectern amplification (e)** are required when `presentation` is true (trajectory R06).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (trajectory R06).  
- **Door occupancy sign (b)** is required when `large_meeting` is true (trajectory R06).  

**Unresolved Cases:**  
- **Main lighting (a)** is now governed by the dedicated [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation] skill, which ensures universal baseline lighting activation for all meeting types.  

**Excluded Possibilities:**  
- **Remote_attendees** or **training** attributes (both false here) did not trigger any device activation in this instance.  

**Alternative Explanations:**  
- The inclusion of **main lighting (a)** is now governed by the dedicated [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation] skill, which ensures foundational readiness regardless of meeting attributes.  
- Other attributes (e.g., `remote_attendees`) may influence device requirements in unobserved scenarios.  

**Citations:**  
- Trajectory R06: `presentation`, `breakout_groups`, and `large_meeting` attributes correlate with devices `c`, `e`, `f`, and `b`.  
- [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation] ensures universal baseline lighting activation.

--- SKILL 2 ---
name: enable-main-lighting-on-room-ready
description: Enable main lighting as a foundational requirement for room readiness

# Enable Main Lighting on Room Ready

## Purpose
Handle baseline lighting activation for all meeting types through a shared atomic capability

## When to Use
When the room is being configured for any meeting type (training, presentation, etc.)

## Inputs / Expected Context
- Room readiness state (implicit trigger for execution)
- No specific attributes required beyond general room setup

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]

## Verification
- The on-list must contain "a" (Main lighting) after execution
- Device status shows "a" as enabled

## Constraints / Guardrails
- Only applicable during initial room setup
- Cannot be used to disable main lighting once enabled
- Must be executed before any other device-specific configurations

## Output
Main lighting (device "a") is enabled and ready for use
