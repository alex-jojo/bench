---
name: dependency-fp05-r11
description: |
  Provisional Skill: Door Position Resolution Requires Prior Wall Network Preparation via Constructed Wall Network
---

### Provisional Skill: **Door Position Resolution Requires Prior Wall Network Preparation**

**Supported Rule**:  
To produce `door_positions`, the `construct-wall-network` skill must be executed first. This ensures the wall network is fully resolved before locating openings.

**Applicability**:  
This rule applies to work orders requiring `door_positions` as a deliverable, where the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric` but not `wall_network` or `split_axes`. The trajectory confirms this dependency chain in **R11** (FP05), where wall network construction is a prerequisite.

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be executed without `construct-wall-network`? The evidence in **R11** rules this out, as wall network construction is required to generate `wall_network`.  
- **Generalization**: This dependency may not apply to all instances (e.g., if walls are pre-networked), but **R11** demonstrates its necessity under the given starting conditions.  

**Observations**:  
- **R11**'s process_score increments by 0.2 per step, confirming each operation's contribution.  
- The final `publish` action succeeds only after `door_positions` is available, validating the dependency chain.  

**Caveat**:  
A single successful trajectory does not establish an absolute rule. Other instances may vary based on starting stock or deliverable requirements.

### Skill: Wall Network Dependency for Door Positioning

**Purpose**  
Ensure `door_positions` can be resolved by first constructing a complete wall network using the `construct-wall-network` skill.

**When to Use**  
This skill is required when the inventory lacks a `wall_network` and the workflow depends on resolving wall geometry for subsequent operations like door positioning.

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `east_metric` (calibrated east fragment)  
- `west_metric` (calibrated west fragment)  

**Workflow**  
1. **Construct Wall Network**: [reuse skill: construct-wall-network | when: wall_network is needed | provides: wall_network]  
2. **Resolve Door Positions**: Execute `resolve_door_positions` using the resolved `wall_network` to generate `door_positions`.

**Verification**  
Confirm the presence of `door_positions` in the inventory after execution. This output is critical for deliverables requiring spatially accurate door placements.

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `construct-wall-network` cannot be rerun).  
- Fails if `wall_network` is missing after skill execution.  

**Output**  
- `door_positions`: Spatially accurate door placements derived from a fully resolved wall network.
