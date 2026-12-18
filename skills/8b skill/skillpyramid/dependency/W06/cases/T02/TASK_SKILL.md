# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by executing core formation, joint shaping, assembly, tuning, and packaging in sequence using direct tool execution, ensuring all prerequisites are met.

## Possible Strategies
1. Execute core formation (`form_core`) and treatment (`treat_core`) sequentially.
2. Shape and activate joints (`shape_joint` → `activate_joint`).
3. Assemble unit with calibrated fixture (`calibrate_bench` → `assemble_unit`).
4. Tune assembled unit (`tune_unit`).
5. Package final product (`package_unit`).
6. Submit completed product-vela via `finish_work_order`.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm starting_stock includes `treat_core` and `activate_joint` (as per dependency-w06-r19).
- **Sequential Execution**: Follow the order `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` (as per dependency-w06-r09).
- **Resource Management**: Monitor work units (24 available) and remaining calls (32) to avoid overuse (as per dependency-w06-r08).

## Execution Checklist
1. **Verify Starting Stock**: Confirm `treat_core` and `activate_joint` are available via `inspect`.  
2. **Form Core**: Execute `form_core` (consumes 1 work unit, 1 call).  
3. **Shape Joint**: Execute `shape_joint` (consumes 1 work unit, 1 call).  
4. **Calibrate Bench**: Execute `calibrate_bench` (consumes 1 work unit, 1 call).  
5. **Assemble Unit**: Execute `assemble_unit` (consumes 1 work unit, 1 call).  
6. **Tune Unit**: Execute `tune_unit` (consumes 1 work unit, 1 call).  
7. **Package Unit**: Execute `package_unit` (consumes 1 work unit, 1 call).  
8. **Submit Product**: Use `finish_work_order` to deliver `product-vela` (costs 0 work units, 0 calls).  

## Cautions
- **Prerequisite Checks**: Skip steps if outputs like `form_core` or `shape_joint` are already in starting_stock.  
- **Resource Limits**: Ensure at least 5 work units remain for the 5-step sequence (24 - 5 = 19 remaining).  
- **No Redundancy**: Avoid repeating steps; each tool is single-use.  
- **Submission Validity**: Confirm all outputs (`form_core`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are in `available_outputs` before using `finish_work_order`.  

Current observations and environment feedback always override this skill.