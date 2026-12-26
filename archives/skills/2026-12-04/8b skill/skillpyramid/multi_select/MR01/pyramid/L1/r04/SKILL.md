---
name: multi-select-mr01-r04
description: |
  Skill: Room Setup for Training and Large Meetings with Attribute-Driven Configuration
---

### Skill: Room Setup for Training and Large Meetings  
**Supported Rules:**  
- **Training (true):** Devices `a` and `b` must be **on**.  
- **Large Meeting (true):** Device `e` must be **on**.  
- **Breakout Groups (true):** No additional device rules are explicitly required in this case.  
- **Remote Attendees/ Presentation (false):** No impact on device states.  

**Observations:**  
- In the successful trajectory (ID: R04), devices `a`, `b`, and `e` were left **on**, while `f` and `y` (initially on) were **turned off**. This aligns with the rules above.  
- The policy prioritizes `a` and `b` for training and `e` for large meetings, overriding initial states.  

**Unresolved Alternatives:**  
- **Breakout Groups (true):** The example does not confirm if additional devices (e.g., `c`, `d`, `g`) are required for breakout groups. This remains untested.  
- **Device `e`'s role:** While `e` was retained, its necessity could depend on other attributes (e.g., breakout groups) not fully explored here.  

**Excluded Possibilities:**  
- Devices `f` and `y` are **not required** in this setup, as they were explicitly turned off despite starting as on.  
- The policy does not mandate `f` or `y` for the given booking attributes.  

**Applicability:**  
This skill applies to bookings with `training: true`, `large_meeting: true`, and `breakout_groups: true`. Adjustments may be needed for other attribute combinations.

## Purpose
Configure room devices for training and large meetings using attribute-driven rules, then explicitly disable non-essential devices.

## When to Use
- When booking attributes include `training: true` and `large_meeting: true`  
- When explicit device deactivation (e.g., `f`, `y`) is required beyond standard configuration  

## Inputs / Expected Context
- Current device states (on-list)  
- Booking attributes: `training`, `large_meeting`, `breakout_groups`, `remote_attendees`, `presentation`  

## Workflow
1. [reuse skill: attribute-driven-device-configuration | when: training or large_meeting is true | provides: attribute-driven device states]  
2. Explicitly turn off devices `f` and `y` if they were initially on.  

## Verification
- Confirm devices `a`, `b`, and `e` are **on** per training/large_meeting rules.  
- Ensure devices `f` and `y` are **off** despite initial states.  

## Constraints / Guardrails
- Relies on the shared skill for core configuration logic.  
- Explicitly disables `f` and `y` regardless of other attributes.  

## Output
- Updated device states compliant with training/large_meeting rules and explicit deactivation of `f`/`y`.
