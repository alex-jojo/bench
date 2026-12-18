---
name: extrusion-positioning-cutting-workflow
description: |
  High-level schema for creating structural elements with openings through sequential extrusion, positioning, and cutting operations
---

### Extrusion-Positioning-Cutting Workflow

**Purpose**  
Define a reusable pattern for generating structural components with openings by sequentially extruding solid forms, resolving positional data, and applying cuts.

**When to Use**  
This workflow is applicable when creating walls with openings, floor slabs, or other structural elements requiring geometric extrusion followed by precise cutting operations.

**Inputs / Expected Context**  
- A solid geometry base (e.g., wall footprints, floor boundaries)  
- Positional data for openings (e.g., door locations, room boundaries)  
- Tools for extrusion, positioning, and cutting operations  

**Workflow**  
1. **Extrusion**: Generate solid geometry from 2D footprints or boundaries using `extrude_walls` or similar tools.  
2. **Positioning**: Resolve precise coordinates for openings using `resolve_door_positions` or analogous tools, ensuring alignment with the extruded geometry.  
3. **Cutting**: Apply openings to the solid geometry via `cut_openings` or equivalent, using positional data as input.  

**Verification**  
Confirm the presence of:  
- Solid geometry output (e.g., `wall_solids`, `floor_slabs`)  
- Positional data output (e.g., `door_positions`, `room_boundaries`)  
- Final cut output (e.g., `walls_with_openings`, `floors_with_openings`)  

**Constraints / Guardrails**  
- Extrusion must precede positioning and cutting.  
- Positioning data must align with the extruded geometry.  
- Cutting operations cannot be applied without valid positional data.  

**Output**  
Structural elements with precisely cut openings, ready for integration into larger assemblies or publication.
