# Product Delivery Sequence with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequence of processing steps to deliver a qualified product by leveraging direct tool execution for atomic operations when prerequisites are met.

## Possible Strategies
1. Confirm starting stock includes `treat_core`, `form_core`, and `activate_joint` (already present).
2. Execute missing steps in dependency order: `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`.
3. Finalize delivery via `deliver` after all acceptance criteria are met.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure `shape_joint` requires `form_core` and `treat_core` (already confirmed via starting stock).
- **Sequential Execution**: Follow `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` to satisfy delivery acceptance rules.
- **Inspection Checks**: Verify intermediate outputs (`shape_joint`, `calibrate_bench`, etc.) via `inspect` before proceeding.

## Execution Checklist
1. **Inspect** to confirm `treat_core`, `form_core`, and `activate_joint` are available (starting stock).  
2. **Execute `shape_joint`** (prerequisites: `form_core`, `treat_core` already present).  
3. **Inspect** to confirm `output:shape_joint` is available.  
4. **Execute `calibrate_bench`** (no additional prerequisites required).  
5. **Inspect** to confirm `output:calibrate_bench` is available.  
6. **Execute `assemble_unit`** (requires `activate_joint` and `shape_joint`, both confirmed).  
7. **Inspect** to confirm `output:assemble_unit` is available.  
8. **Execute `tune_unit`** (requires `assemble_unit` and `calibrate_bench`, both confirmed).  
9. **Inspect** to confirm `output:tune_unit` is available.  
10. **Execute `package_unit`** (requires `tune_unit` and `assemble_unit`, both confirmed).  
11. **Inspect** to confirm `output:package_unit` is available.  
12. **Submit** via `deliver` to complete delivery acceptance.  

## Cautions
- **Prerequisite Enforcement**: Skip steps if outputs are already confirmed via inspection.  
- **Tool-Specific**: Ensure `deliver` is used only after all required outputs (`package_unit`) are available.  
- **Resource Limits**: Monitor `work_units` (24 available) to avoid exceeding limits during processing.  
- **Order Sensitivity**: Reordering steps may cause missing prerequisites (e.g., `assemble_unit` requires `calibrate_bench`).  

Current observations and environment feedback always override this skill.