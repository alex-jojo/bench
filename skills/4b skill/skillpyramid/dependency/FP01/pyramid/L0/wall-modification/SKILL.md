---
name: wall-modification
description: |
  Process walls and their associated openings and floor slabs.
---

# Wall Modification

## Purpose
Provide a reusable capability to modify walls, resolve openings, and create floor slabs in a coordinated workflow.

## When to Use
When adjusting wall structures, positioning openings, or generating floor slabs as part of a larger architectural model.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
1. **Resolve door positions** to map openings in model coordinates.
2. **Cut openings** in wall solids to create openings.
3. **Build floor slabs** using room boundaries and wall networks.

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
