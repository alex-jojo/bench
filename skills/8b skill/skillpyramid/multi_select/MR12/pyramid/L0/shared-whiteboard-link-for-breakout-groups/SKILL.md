---
name: shared-whiteboard-link-for-breakout-groups
description: |
  Enables the shared whiteboard link (f) when breakout_groups is true
---

### Shared Whiteboard Link for Breakout Groups

**Purpose**  
Enable the shared whiteboard link (f) specifically for breakout group collaboration.

**When to Use**  
When `breakout_groups` is explicitly true, regardless of other attributes like training, remote attendees, or meeting size.

**Inputs / Expected Context**  
- `breakout_groups` = true  
- No conflicting attribute overrides (e.g., no explicit exclusion of whiteboard links)

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. **Verify** the device is active in the final on-list.  

**Verification**  
Confirm "f" is included in the `on` array after calling `ready()`.

**Constraints / Guardrails**  
- Only activates when `breakout_groups` is true.  
- Does not apply to scenarios without breakout groups (e.g., large meetings without splits).  
- No dependencies on other devices (e.g., lighting or occupancy signs).  

**Output**  
The shared whiteboard link (f) is enabled and confirmed as part of the room setup.
