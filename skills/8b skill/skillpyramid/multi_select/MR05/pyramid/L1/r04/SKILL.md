---
name: multi-select-mr05-r04
description: |
  Skill: Provisional Device Requirements for Large Meetings with Presentations and Breakout Groups
---

### Skill: Provisional Device Requirements for Large Meetings with Presentations and Breakout Groups

**Purpose**  
Provides device setup for large meetings with presentations, building on foundational base devices.

**When to Use**  
When large_meeting = true and presentation = true. Requires base devices (a, b) via reuse and projector (c) for presentations.

**Inputs / Expected Context**  
- large_meeting = true  
- presentation = true  
- No explicit exclusion of base devices (a, b) or projector (c)  

**Workflow**  
1. [reuse skill: base-devices-setup | when: true | provides: base devices (a, b)]  
2. Enable **Projector (c)** to support presentations (presentation = true).  

**Verification**  
Confirm the reused base devices (a, b) and **Projector (c)** are enabled in the on-list before proceeding.  

**Constraints / Guardrails**  
- Base devices (a, b) are **always required** via reuse and cannot be excluded.  
- **Projector (c)** is conditionally required only for presentations.  

**Output**  
The room is equipped with **Main lighting (a)**, **Door occupancy sign (b)**, and **Projector (c)**, ensuring visibility, status indication, and presentation support for large meetings.
