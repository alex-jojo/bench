---
name: sequential-model-assembly-schema
description: |
  High-level workflow for structured architectural model composition
---

# Sequential Model Assembly Schema

## Purpose
Provides a modular framework for assembling architectural models through phase-based processing, ensuring geometric consistency and dependency resolution.

## When to Use
When constructing complete architectural models requiring wall networks, extrusion, door openings, room tracing, and floor slabs in defined sequences.

## Inputs / Expected Context
- Fragmented drawing sheets (east/west metrics)
- Calibrated plan assemblies
- Wall axis networks and intersections
- Room boundary definitions
- Scheduled door openings

## Workflow
1. **Wall Network Formation**  
   - Stitch sheets → Extract wall axes → Split intersections → Weld endpoints  
   *Establishes geometric foundation for structural elements*

2. **Wall Construction**  
   - Build wall footprints → Extrude walls → Resolve door positions → Cut openings  
   *Creates full-height walls with scheduled openings*

3. **Room and Floor Integration**  
   - Trace rooms → Build floor slabs  
   *Aligns structural elements with spatial organization*

4. **Final Validation**  
   - Verify all required outputs (walls_with_openings, floor_slabs, room_boundaries)  
   *Ensures completeness for publication*

## Verification
Confirm sequential output production:  
- wall_network → wall_solids → door_positions → walls_with_openings  
- room_boundaries → floor_slabs  
- All intermediate artifacts must be present before final publication

## Constraints / Guardrails
- Strict step-ordering: No skipped phases in the assembly sequence  
- Dependency validation: Each phase requires prior phase outputs  
- No tool reuse: Processing operations cannot be repeated after completion

## Output
Fully assembled architectural model with:  
- Structured wall systems (with openings)  
- Defined room boundaries  
- Constructed floor slabs  
- Validated geometric consistency across all components
