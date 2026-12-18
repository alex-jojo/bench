---
name: dependency-w01-r10
description: |
  Provisional Skill: Product-Nova Assembly Sequence
---

### Provisional Skill: Product-Nova Assembly Sequence  
**Supported Rules**:  
1. **Core Preparation**: `treat_core` → `form_core` (treatment precedes forming).  
2. **Joint Processing**: `activate_joint` → `shape_joint` (activation precedes shaping).  
3. **Integration**: `calibrate_bench` must occur after joint shaping but before assembly.  
4. **Finalization**: `assemble_unit` → `tune_unit` → `finish_work_order` (assembly and tuning are prerequisites for submission).  
5. **Output Dependencies**: All outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`) are required for submission.  

**Observations**:  
- The trajectory successfully completes all seven required outputs in sequence, with no irreversible failures.  
- `finish_work_order` is valid only after all seven outputs are available (confirmed by `available_outputs` in step 8).  
- The order of operations is fixed in this case; deviations (e.g., calibrating before joint shaping) would violate dependencies.  

**Unresolved Cases**:  
- **Alternative Calibration Timing**: While `calibrate_bench` is performed here after joint shaping, the rules do not explicitly prohibit calibrating earlier (e.g., after core forming but before joint activation).  
- **Tuning Necessity**: The inclusion of `tune_unit` is inferred from the trajectory but not explicitly mandated by the tools’ descriptions, leaving room for alternative workflows without it.  

**Evidence Rules Out**:  
- Skipping `treat_core` or `form_core` would prevent `form_core` from being available for assembly.  
- Submitting before all seven outputs are complete (e.g., omitting `tune_unit`) would fail, as confirmed by the terminal `new_required_outputs_completed` count.  

**Applicability**: This sequence is valid for product-nova orders requiring all seven outputs. Other orders (e.g., local targets) may have different rules.
