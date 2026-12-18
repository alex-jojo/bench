---
name: main-lighting-enabling
description: |
  Ensures main lighting is enabled for all meetings as a baseline requirement
---

### Skill: Main Lighting Enabling

**Purpose**  
Guarantees main lighting is activated for any meeting, regardless of other attributes.

**When to Use**  
Always, as main lighting is universally required for visibility in any meeting scenario.

**Inputs / Expected Context**  
No specific inputs; this skill is triggered by any meeting setup.

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: unconditional enablement | provides: baseline lighting]  
2. Enable device `a` (Main lighting) unconditionally.  
3. Confirm activation via system status check.

**Verification**  
- Main lighting (a) must be in the on-list after execution.  
- No additional devices or conditions are required for this skill.

**Constraints / Guardrails**  
- This skill is always required and cannot be omitted.  
- No attributes (e.g., `training`, `remote_attendees`) influence its necessity.  
- Cannot be combined with other skills due to its universal applicability.

**Output**  
The on-list must include device `a` (Main lighting) as a confirmed, unconditionally enabled device.
