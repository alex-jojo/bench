---
name: dependency-fp04-r07
description: |
  Skill: **Build Floor Slabs as a Required Step**
---

### Skill: **Build Floor Slabs as a Required Step**
**Supported Rules**:  
- The deliverable **floor_slabs** must be explicitly generated via the `build_floor_slabs` tool.  
- This tool is **not implicitly derived** from other operations (e.g., wall extrusion or axis splitting).  
- The trajectory **fails to include** `build_floor_slabs`, leading to a rejected publication.  

**Observations**:  
- Trajectory R07’s final `publish` step lacks `floor_slabs` in the inventory, directly causing rejection.  
- Starting_stock and intermediate outputs (e.g., `wall_solids`, `wall_network`) do not produce `floor_slabs` via any listed tool.  
- The absence of `build_floor_slabs` in the steps confirms it is **required** for the target deliverable.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `floor_slabs` be generated via an unlisted or reordered tool? The evidence rules this out, as all tools are explicitly defined.  
- **Dependency order**: Is `build_floor_slabs` contingent on prior steps (e.g., `trace_rooms`)? The trajectory’s failure does not confirm or deny this, as the missing step is definitive.  

**Applicability**:  
- Use `build_floor_slabs` **after** wall-related operations (e.g., `extrude_walls`) to ensure floor slabs are constructed.  
- Verify `floor_slabs` is in the inventory before invoking `publish`.  

**Citation**: Trajectory R07 (FP04) explicitly omits `build_floor_slabs`, resulting in a publication rejection. This establishes the necessity of the tool for the deliverable.
