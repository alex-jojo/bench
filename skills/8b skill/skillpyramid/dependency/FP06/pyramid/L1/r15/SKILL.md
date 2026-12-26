---
name: dependency-fp06-r15
description: |
  Provisional Skill: Floor Slab Construction Dependency with Wall Preparation Reuse
---

### Provisional Skill: Floor Slab Construction Dependency with Wall Preparation Reuse  
**Purpose**  
Ensure `floor_slabs` is generated before publication by integrating wall preparation workflow via reuse.  

**When to Use**  
When the required deliverable is `floor_slabs` and the inventory includes `assembled_plan` and `metric_mosaic` but lacks `walls_with_openings` or `wall_network`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- (Implicitly requires outputs from `wall-preparation-sequence` via reuse)  

**Workflow**  
1. **Reuse Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` | provides: `walls_with_openings`, `wall_network`]  
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` after wall preparation completes.  

**Verification**  
Confirm `floor_slabs` is present in inventory before calling `publish`.  

**Constraints / Guardrails**  
- Must execute `wall-preparation-sequence` first due to dependency chain.  
- Single-use: Cannot repeat wall preparation or floor slab construction.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  

**Output**  
- `floor_slabs`  
- (Indirectly provides `walls_with_openings`, `wall_network` via reused skill)
