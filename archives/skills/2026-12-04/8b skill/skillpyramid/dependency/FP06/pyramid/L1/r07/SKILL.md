---
name: dependency-fp06-r07
description: |
  Skill: Build Floor Slabs Precedes Publication with Prerequisite Validation
---

### Skill: Build Floor Slabs Precedes Publication with Prerequisite Validation  
**Supported Rule**: To satisfy the deliverable "floor_slabs," the `build_floor_slabs` tool must be executed before `publish`.  
**Applicability**: This rule applies when the required output `floor_slabs` is absent from the inventory at the time of publication.  
**Observations**:  
- Trajectory `R07` failed because `floor_slabs` was never produced (steps only used `split_intersections`, `weld_endpoints`, and `build_wall_footprints`).  
- The `build_floor_slabs` tool is explicitly required to generate the deliverable but was omitted.  
**Untested Possibility**: Could `floor_slabs` be derived from other outputs (e.g., `metric_mosaic` or `assembled_plan`)? The evidence rules this out, as no tool in the workflow produces `floor_slabs` except `build_floor_slabs`.  
**Alternative Explanation**: If `floor_slabs` were already in the starting stock, publication might succeed. However, the starting stock explicitly lists `assembled_plan`, `metric_mosaic`, and `source_sheets`—not `floor_slabs`.  
**Caveat**: This rule is conditional on the absence of `floor_slabs` in the inventory. A single instance cannot confirm an "always" requirement, but the evidence here definitively links the missing tool to the failure.

## Workflow
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan are required | provides: validated dependencies]  
2. Confirm `floor_slabs` is absent from the inventory.  
3. Execute `build_floor_slabs` to generate `floor_slabs`.  
4. Proceed to `publish` only after `floor_slabs` is confirmed in the inventory.  

## Constraints / Guardrails
- Fails if `floor_slabs` is already present in the inventory.  
- Requires explicit execution of `build_floor_slabs` when `floor_slabs` is missing.  
- Cannot be used independently without prerequisite tools for dependency validation.
