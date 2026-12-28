# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To assemble a qualified product-luma by leveraging pre-synthesized core and joint components through sequential processing and toolchain dependencies.

## Possible Strategies
1. **Core Shaping**: Use the pre-supplied `activate_joint` to execute `shape_joint` (required for product-luma acceptance).  
2. **Assembly Chain**: Follow the sequence `assemble_unit → tune_unit → package_unit` to finalize the product.  
3. **Validation**: Ensure all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are generated before submission.  

## Retrieved Lessons
- **Sequential-Core-Assembly-Pattern**: Core processing (`form_core`, `shape_joint`) must precede assembly (`assemble_unit`, `tune_unit`, `package_unit`).  
- **Dependency-W02-R05**: Product-luma requires `assemble_unit` and the sequence `form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit`.  
- **Dependency-W02-R01**: Pre-supplied `form_core` and `calibrate_bench` reduce redundant steps.  

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` (requires `activate_joint` from starting stock).  
2. **Assemble Unit**: Execute `assemble_unit` (requires `form_core` from starting stock).  
3. **Tune Unit**: Run `tune_unit` (requires `assemble_unit` output).  
4. **Package Unit**: Execute `package_unit` (requires `tune_unit` output).  
5. **Submit**: Use `finish_work_order` to submit the completed product-luma.  

## Cautions
- Missing any step (e.g., `shape_joint`, `assemble_unit`) invalidates the work order.  
- The sequence `shape_joint → assemble_unit → tune_unit → package_unit` is critical; reordering steps may fail acceptance.  
- Confirm all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present before submission.  
- Work units are limited; prioritize steps that generate essential outputs first.  

Current observations and environment feedback always override this skill.