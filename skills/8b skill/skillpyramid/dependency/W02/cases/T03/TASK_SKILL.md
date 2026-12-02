# Product Nova Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-nova using sequential processing with prerequisite validation.

## Possible Strategies
Execute `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` in sequence, then submit via `finish_work_order`.

## Retrieved Lessons
- **dependency-w02-r10**: Sequential processing with validation ensures all required outputs are met.
- **dependency-w02-r09**: Core and joint preparation steps must be validated before assembly.
- **dependency-w02-r07**: Assembly workflow requires sequential execution of joint activation, shaping, assembly, and tuning.

## Execution Checklist
1. **Verify Inputs**: Confirm `treat_core`, `activate_joint`, and `form_core` are present in starting_stock.
2. **Calibrate Bench**: Run `calibrate_bench` to produce `calibrate_bench` output.
3. **Assemble Unit**: Run `assemble_unit` to produce `assemble_unit` output.
4. **Tune Unit**: Run `tune_unit` to finalize adjustments.
5. **Package Unit**: Run `package_unit` to prepare for submission.
6. **Submit**: Use `finish_work_order` to submit the product-nova.

## Cautions
- Ensure all prerequisites are met before processing.
- Avoid repeating operations to prevent workpiece scrap.
- Check `available_outputs` after each step to confirm completion.
- Use `inspect` to verify intermediate results and resource availability.

Current observations and environment feedback always override this skill.