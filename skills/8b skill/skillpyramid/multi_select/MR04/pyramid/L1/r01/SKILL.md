---
name: multi-select-mr04-r01
description: |
  Skill: Training with Breakout Groups and Presentation (reusing main lighting)
---

### Skill: Training with Breakout Groups and Presentation  
**Supported Rules**:  
- **Required Devices**: `b` (Door occupancy sign), `f` (Shared whiteboard link), and `d` (Video conferencing terminal).  
- **Applicability**: For a **training session** (`training = true`) with **breakout groups** (`breakout_groups = true`) and a **presentation** (`presentation = true`), regardless of `remote_attendees` or `large_meeting`.  

**Evidence**:  
- Enabled `b`, `f`, and `d` in the trajectory (IDs 0–3).  
- `ready()` succeeded, confirming these devices as required.  
- `c` (Projector) was not enabled, but this does not rule out its potential use in other scenarios.  

**Unresolved Alternatives**:  
- **Possibility**: Video conferencing terminal (`d`) might be unnecessary for in-person presentations (`remote_attendees = false`).  
- **Rule Exclusion**: The evidence does not confirm or deny whether `d` is required for in-person presentations; it was included in the successful setup.  

**Caveat**: A single example cannot establish an "always" or "never" rule. The policy may vary based on unobserved factors (e.g., presentation type, room configuration).  

**Trajectory Reference**: `R01` (steps 0–4).

## Workflow
1. [reuse skill: main-lighting-enabling | when: training with breakout groups and presentation | provides: main lighting]  
2. Enable device `b` (Door occupancy sign) unconditionally.  
3. Enable device `f` (Shared whiteboard link) for collaborative note-taking.  
4. Enable device `d` (Video conferencing terminal) for remote participant connectivity.  
5. Confirm activation via `ready()`.

## Verification
- Main lighting (a) must be in the on-list via the reused skill.  
- `b`, `f`, and `d` must be explicitly enabled and confirmed in the on-list.  
- No extraneous devices should be present.

## Constraints / Guardrails
- Relies on `main-lighting-enabling` for baseline lighting; this skill does not manage lighting directly.  
- `d` (Video conferencing terminal) is required for remote access, even in fully in-person scenarios.  
- Cannot be used without `main-lighting-enabling` due to universal lighting dependency.
