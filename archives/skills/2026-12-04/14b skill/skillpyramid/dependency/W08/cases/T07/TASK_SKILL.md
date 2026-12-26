# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute product delivery workflow for targets requiring multiple processed outputs, leveraging pre-existing core and joint outputs while ensuring all acceptance rules are met.

## Possible Strategies
Follow conditional processing sequence to complete missing assembly, calibration, tuning, and packaging steps, then deliver using the specified submission tool. Reuse calibrate-bench as prerequisite where needed.

## Retrieved Lessons
- From dependency-w08-r09: Product delivery requires six specific outputs (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) which must be completed in valid sequence
- From dependency-w08-r07: Product-Nova assembly requires shape_joint, assemble_unit, calibrate_bench, and tune_unit in specific sequence when starting with activated joint and formed core

## Execution Checklist
1. Use `inspect` to confirm available outputs and remaining resources
2. If missing, execute `shape_joint` to produce shaped joint output
3. If missing, execute `assemble_unit` to produce assembly-station output
4. If missing, execute `calibrate_bench` to produce calibrated fixture output (prerequisite for tune_unit)
5. If missing, execute `tune_unit` to produce tuning-station output
6. If missing, execute `package_unit` to produce packaging-station output
7. Confirm all required outputs are available via `inspect`
8. Use `deliver` submission tool to complete work order

## Cautions
- Repeating completed operations will permanently scrap the workpiece
- Ensure calibrate_bench is completed before tune_unit and package_unit
- Monitor work units to avoid exhaustion (only 24 available)
- Verify all acceptance rules are met before delivery
- Do not assume alternative sequences without explicit validation

Current observations and environment feedback always override this skill.