---
name: dependency-fp05-r03
description: |
  Provisional Skill: **Build Floor Slabs Before Submission**
---

### Provisional Skill: **Build Floor Slabs Before Submission**

**Supported Rules:**  
- To deliver the "complete_model" (room floors + walls with door openings), **`floor_slabs`** must be present in the inventory at submission time.  
- The trajectory confirms that **`walls_with_openings`** (from `cut_openings`) and other prerequisites were completed, but **`floor_slabs`** were never generated. This explains the `publication_rejected` outcome (observed in step 6).  

**Applicability:**  
- **Required:** If the target includes "room floors," `build_floor_slabs` must be executed **after** wall-related steps (e.g., `cut_openings`) but **before** `publish`.  
- **Untested Possibility:** Could `floor_slabs` be generated earlier in the workflow? The evidence does not rule this out, but the current trajectory shows it was omitted.  

## Workflow
1. [reuse skill: wall-network-preparation | when: wall geometry assembly | provides: connected wall network]
2. Execute `build_floor_slabs` to generate `floor_slabs` using the prepared wall network as context

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration)
- Valid `wall_network` (produced by wall-network-preparation)
- `walls_with_openings` (from `cut_openings`)

## Verification
Confirm `floor_slabs` is present in available_outputs after execution

## Constraints / Guardrails
- Must be executed after wall-network-preparation and `cut_openings`
- Cannot be rerun after completion (single-use processing)
- Requires valid `wall_network` and `walls_with_openings` for successful execution

## Output
`floor_slabs` (room floor geometry ready for final model assembly)
