---
name: dependency-w11-r09
description: |
  Provisional Skill: Product Delivery Workflow
---

### Provisional Skill: Product Delivery Workflow  
**Supported Rules**:  
1. **Core Formation**: `form_core` must be executed first to produce the formed core, as it is a prerequisite for subsequent assembly steps.  
2. **Assembly Dependency**: `assemble_unit` requires the formed core (`form_core`) and activated joint (`activate_joint` from starting stock) to generate the assembly-station output.  
3. **Joint Shaping**: `shape_joint` depends on the activated joint (already available) and must precede calibration.  
4. **Calibration Requirement**: `calibrate_bench` is necessary before tuning (`tune_unit`) to ensure fixture alignment.  
5. **Tuning and Packaging**: `tune_unit` and `package_unit` are sequential steps that require prior assembly, shaping, and calibration.  
6. **Delivery**: `deliver` is the final step, requiring all outputs from `form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, and `package_unit`, plus the pre-existing `activate_joint` and `treat_core` from starting stock.  

**Observations**:  
- The trajectory confirms that the sequence `form_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver` completes the product delivery target with 7 calls, using 6 work units.  
- Starting stock provides `activate_joint` and `treat_core`, eliminating the need to process those tools.  
- All intermediate outputs are additive, and no steps were repeated or skipped.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out scenarios where `calibrate_bench` or `tune_unit` might be reordered independently, but this trajectory validates the observed sequence.  
- **Tool Redundancy**: The `inspect` tool is not used, so its role in verifying dependencies or resource constraints remains untested in this context.  

**Applicability**: This skill applies to product delivery orders requiring the listed tools and starting stock. It does not generalize to local orders or workflows with different starting materials.
