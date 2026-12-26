---
name: dependency-fp09-r02
description: |
  Provisional Skill: Room Boundary Tracing with Wall Network Prerequisites
---

### Provisional Skill: Room Boundary Tracing with Wall Network Prerequisites  
**Supported Rule**:  
To produce `floor_slabs`, the operation `trace_rooms` (which generates `room_boundaries`) must be completed **after** constructing a calibrated wall network. This dependency is inferred from the trajectory where wall network construction (via `split_intersections`, `weld_endpoints`, and fragment calibration) precedes `trace_rooms` and `build_floor_slabs`.  

**Observations Establishing Conditions**:  
1. **Sequential Execution**: The trajectory shows wall network construction (steps 1–4) precedes `trace_rooms` (step 6) and `build_floor_slabs` (step 7), confirming the dependency chain.  
2. **Inventory Dependency**: The `room_boundaries` output is only available after the wall network is fully constructed, validating the prerequisite.  
3. **Process Score Validation**: The cumulative `process_score` includes rewards for wall network construction (steps 1–4) and `trace_rooms` (step 6), emphasizing their sequential relationship.  

**Untested Possibility vs. Rules Out**:  
- **Untested Possibility**: Could `trace_rooms` occur without a calibrated wall network in alternate scenarios?  
- **Evidence Rules Out**: The trajectory’s success depends on wall network construction preceding `trace_rooms`, and no alternative path exists in this instance. However, this does not establish an absolute rule (e.g., "always" requires wall network construction), as the problem notes single examples cannot define universal constraints.  

**Alternative Explanations**:  
- If `room_boundaries` were derived from another method (e.g., `wall_network`), the dependency might differ. However, the trajectory does not explore such alternatives.  
- The `floor_slabs` production might rely on additional steps (e.g., `extrude_walls`), but the trajectory’s success does not require them, suggesting they are optional or handled implicitly.  

**Applicability**:  
This rule applies to work orders requiring `floor_slabs` as a deliverable, provided the inventory includes a calibrated wall network and the process adheres to the observed sequence.  

**Citation**: Trajectory `R02` (FP09) demonstrates the dependency via steps 1–7 and the accepted publication.

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall network construction | provides: calibrated wall network]  
2. Execute `trace_rooms` to generate `room_boundaries`  
3. Execute `build_floor_slabs` to produce `floor_slabs`  

## Verification
Confirm presence of `wall_network`, `room_boundaries`, and `floor_slabs` in inventory after execution.  

## Constraints / Guardrails
- Requires calibrated wall network as a prerequisite  
- Cannot be applied to non-fragmented drawings  
- Must precede floor slab construction operations
