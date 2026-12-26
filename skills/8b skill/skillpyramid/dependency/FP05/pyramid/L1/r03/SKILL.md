---
name: dependency-fp05-r03
description: |
  Ensures floor slabs are constructed after wall network resolution
---

### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Purpose**  
Guarantees floor slabs are built only after wall network resolution, ensuring structural completeness for downstream operations.

**When to Use**  
This skill is required when the inventory lacks `floor_slabs` and the workflow depends on resolving wall geometry before constructing floors.  

**Inputs / Expected Context**  
- `wall_network` (from `construct-wall-network`)  
- No direct inputs; assumes prerequisite wall network construction  

**Workflow**  
1. **Wall Network Resolution**: [reuse skill: construct-wall-network | when: wall_network missing | provides: resolved wall geometry]  
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` as a foundational layer.  

**Verification**  
Confirm `floor_slabs` exists in inventory after execution. This output is critical for publication and subsequent structural operations.  

**Constraints / Guardrails**  
- Requires successful completion of `construct-wall-network` before proceeding.  
- Cannot reuse completed steps (e.g., `build_floor_slabs` cannot be rerun).  
- Fails if `wall_network` is missing from inventory.  

**Output**  
- `floor_slabs`: Constructed floor slabs dependent on resolved wall network geometry
