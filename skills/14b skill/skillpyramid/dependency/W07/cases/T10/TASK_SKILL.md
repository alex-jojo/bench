# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery when starting with a treated core output, ensuring all required processing steps are completed in sequence with minimal resource use.

## Possible Strategies
Follow sequential processing chain from core treatment through assembly, tuning, packaging, and delivery using minimal calls and work units. Verify availability of all required outputs before submission.

## Retrieved Lessons
- **sequential-product-assembly-delivery**: Provides abstract processing sequence for core treatment, joint shaping, assembly, calibration, tuning, packaging, and delivery.
- **dependency-w07-r08**: Confirms delivery requires form_core, assemble_unit, calibrate_bench, tune_unit, and package_unit outputs.
- **dependency-w07-r07**: Highlights that pre-existing form_core and treat_core eliminate need for their respective processing steps.

## Execution Checklist
1. **Verify Starting Stock**: Use `inspect` to confirm `output:treat_core` is present (as stated in starting_stock).
2. **Form Core**: If `output:form_core` is missing, execute `form_core` (costs 1 work unit).
3. **Shape Joint**: Execute `shape_joint` (costs 1 work unit).
4. **Activate Joint**: Execute `activate_joint` (costs 1 work unit).
5. **Assemble Unit**: Execute `assemble_unit` (costs 1 work unit).
6. **Calibrate Bench**: Execute `calibrate_bench` (costs 1 work unit).
7. **Tune Unit**: Execute `tune_unit` (costs 1 work unit).
8. **Package Unit**: Execute `package_unit` (costs 1 work unit).
9. **Final Inspection**: Use `inspect` to confirm all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.
10. **Submit for Delivery**: Execute `deliver` to complete the work order.

## Cautions
- Avoid repeating operations that would scrap the workpiece (e.g., re-running `form_core` after successful completion).
- Ensure all prerequisites are met before executing delivery. Missing outputs will fail submission.
- Use `inspect` between steps to confirm output availability and prevent wasted work units on redundant processing.

Current observations and environment feedback always override this skill.