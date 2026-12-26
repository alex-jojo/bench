---
name: dependency-fp01-r16
description: |
  Door Position Resolution Workflow with Reused Plan Preparation
---

### Door Position Resolution Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), reuse the foundational plan preparation workflow, then resolve door positions using the resulting wall network.  

**Applicability:**  
This workflow was confirmed in trajectory **R16**. The plan preparation workflow (`plan-preparation-workflow`) provides the necessary `wall_network` for door positioning. While alternative paths (e.g., direct use of `wall_axes`) are theoretically possible, the observed success of this sequence validates its reuse.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` operate directly on `wall_axes` without splitting/welding? The evidence does not rule this out, but the validated sequence remains the recommended approach.  

**Inventory Constraints:**  
Submission (`publish`) requires `door_positions` and all dependencies (e.g., `assembled_plan`, `east_metric`, `west_metric`). Intermediate outputs like `split_axes` and `wall_network` are transient but critical for processing.  

**Note:** This rule applies to this instance but does not preclude other valid workflows in different contexts.

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Resolve door positions using the connected wall network (`resolve_door_positions`)

## Verification
Confirm presence of:
- `door_positions`
- All dependencies from `plan-preparation-workflow` (assembled_plan, split_axes, wall_network, room_boundaries)

## Constraints / Guardrails
- Must be executed after `plan-preparation-workflow` completes successfully
- Cannot be reused if starting_stock already contains `wall_network`
- Fails if `plan-preparation-workflow` produces invalid metrics or incomplete outputs

## Output
Door positions in model coordinates (`door_positions`)
