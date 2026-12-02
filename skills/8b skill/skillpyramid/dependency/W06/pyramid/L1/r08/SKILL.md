---
name: dependency-w06-r08
description: |
  Sequential Processing for Product Delivery with Reused Joint Shaping
---

### Provisional Skill: Sequential Processing for Product Delivery with Reused Joint Shaping  
**Supported Rules**:  
1. **Dependency Chain**: To deliver a product, the following steps must be executed in this order:  
   - [reuse skill: reuse-shape-joint | when: output:activate_joint is available | provides: shaped joint output]  
   - `assemble_unit` (requires `output:shape_joint` and `output:activate_joint` from starting stock).  
   - `calibrate_bench` (required to generate `output:calibrate_bench`, not in starting stock).  
   - `tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`).  
   - `package_unit` (requires all prior outputs).  
   - `deliver` (final step requiring all outputs: `assemble_unit`, `calibrate_bench`, `package_unit`, and starting stock items `form_core`, `treat_core`, `activate_joint`).  

2. **Resource Constraints**:  
   - Each step consumes 1 work unit (total 5 units spent in this trajectory).  
   - No step can be skipped without risking incomplete outputs (e.g., omitting `calibrate_bench` would leave `output:calibrate_bench` missing for `tune_unit`).  

**Applicability**:  
- Valid for product delivery orders where starting stock includes `form_core`, `treat_core`, and `activate_joint`.  
- Assumes the target requires all outputs listed in the acceptance rule (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_bench` be omitted if `tune_unit` relies on other inputs? The evidence rules this out here, as `tune_unit` explicitly requires `output:calibrate_bench`.  
- **Parallelism**: Could steps like `shape_joint` and `assemble_unit` be reordered? The trajectory’s success depends on `shape_joint` preceding `assemble_unit`, but this may not generalize to all scenarios.  

**Caveats**:  
- This sequence is derived from a single successful trajectory and cannot establish universal rules.  
- Starting stock variations (e.g., missing `activate_joint`) would alter required steps.
