---
name: dependency-fp06-r19
description: |
  Skill: Building Floor Slabs After Room Boundaries
---

### Skill: Building Floor Slabs After Room Boundaries  
**Supported Rule**: When the target output is `floor_slabs`, and `room_boundaries` is available in the inventory, the missing processing step is `build_floor_slabs`.  
**Applicability**: This rule applies to work orders requiring `floor_slabs` as the final deliverable, provided `room_boundaries` (from `trace_rooms`) is present.  
**Observations**:  
- Trajectory **R19** failed because `floor_slabs` was never generated. The steps traced rooms (producing `room_boundaries`) but skipped `build_floor_slabs`, leading to a rejected publication.  
- The inventory after step 4 included `room_boundaries`, which is a prerequisite for `build_floor_slabs` (as implied by tool dependencies).  
**Unresolved Cases**:  
- **Alternative**: Could `floor_slabs` be generated without `room_boundaries` in other contexts? The evidence here rules this out for this instance, but it remains untested.  
- **Untested Possibility**: If `room_boundaries` are absent, might other tools (e.g., `wall_network`) suffice? This requires further validation.  
**Caveat**: This rule is provisional and derived from a single trajectory. It does not establish an absolute "always" or "never" requirement.
