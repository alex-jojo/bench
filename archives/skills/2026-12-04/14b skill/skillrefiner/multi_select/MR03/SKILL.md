---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Policy

**Core Rules:**
- When *presentation* is true:  
  - Devices **a** and **b** must be **on**.  
  - If *large_meeting* is true: turn on **c** and **e**.  
  - If *remote_attendees* is true: turn on **d**.  
  - If *training* is true: turn on **d** and turn off **f** and **y**.  

- When *breakout_groups* is true:  
  - Turn on **a** and **c**.  
  - Turn off **x** and **y**.  

- When *training* and *breakout_groups* are both true:  
  - **y** must be **off** (overrides other rules).  

- When *breakout_groups* is false:  
  - Turn off **f**.  

**Verification Guardrails:**  
1. Evaluate **all five attributes** (presentation, remote_attendees, training, large_meeting, breakout_groups) for every device decision.  
2. Explicitly verify **every device** against the policy before calling `ready()`, even if initial observations suggest correctness.  
3. Do not assume devices not explicitly modified are already correct.  

## Procedure

Read the current task, apply the policy, and use the available tools to finish.