---
name: dependency-fp01-r19
description: |
  **Provisional Skill:** This skill addresses incomplete model publication by integrating missing wall modifications and floor slab operations through reusable lower-level capabilities.
---

# Wall Modification Integration

## Purpose
Provide a reusable capability to integrate missing wall modifications and floor slab operations using established lower-level skills.

## When to Use
When addressing incomplete model publications requiring wall adjustments, opening resolutions, or floor slab generation.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions
- Existing calibrated sheets (east_metric, west_metric)
- Assembled plan (assembled_plan)

## Workflow
[reuse skill: wall_modification | when: modifying walls, resolving openings, building floor slabs | provides: modified walls with openings and floor slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps
- Requires valid wall axes, network, and room boundaries for accurate modifications
- Must follow the sequence of resolving openings before cutting them
- Cannot bypass calibration steps (east_metric, west_metric) without proper validation

## Output
Integrated wall modifications with scheduled openings and floor slabs, ready for final model publication
