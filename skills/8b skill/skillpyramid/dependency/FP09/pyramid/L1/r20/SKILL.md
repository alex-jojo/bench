---
name: dependency-fp09-r20
description: |
  Construct floor slabs using a calibrated wall network and room boundaries.
---

### Purpose
Produce `floor_slabs` by leveraging a calibrated wall network and room boundaries through `build_floor_slabs`.

### When to Use
After establishing a wall network via fragment calibration and intersection processing, and identifying room boundaries.

### Inputs / Expected Context
- `wall_network` from fragment calibration and intersection processing
- `room_boundaries` from room tracing operations
- Available `build_floor_slabs` tool

### Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall_network needed | provides: wall_network]
2. Execute `trace_rooms` to generate `room_boundaries`.
3. Apply `build_floor_slabs` using `wall_network` and `room_boundaries` to produce `floor_slabs`.

### Verification
Confirm presence of `floor_slabs` in inventory after execution.

### Constraints / Guardrails
- Requires prior calibration of fragments and intersection processing
- Must follow room boundary tracing operations
- Cannot operate without `build_floor_slabs` availability

### Output
`floor_slabs` for structural completion
