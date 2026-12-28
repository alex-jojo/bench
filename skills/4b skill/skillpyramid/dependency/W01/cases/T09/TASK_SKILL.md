# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce and deliver a qualified product, ensuring all intermediate outputs are generated in defined order.

## Possible Strategies
Follow the canonical product-assembly-workflow to sequence core treatment, forming, joint activation, assembly, calibration, tuning, and packaging before delivery. Emphasize required outputs for delivery and ensure all steps are performed in order.

## Retrieved Lessons
- **product-assembly-workflow**: Defines sequential processing order for core treatment, forming, joint activation, assembly, calibration, tuning, and packaging.
- **dependency-w01-r05**: Emphasizes that the assemble_unit output fulfills the target, allowing submission via finish_work_order.
- **dependency-w01-r09**: Confirms that treat_core is pre-supplied and not part of the processing chain.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce the formed core output. Ensure `treat_core` is pre-supplied and no further processing is needed.
2. **Activate Joint**: Run `activate_joint` to produce the activated joint output.
3. **Shape Joint**: Run `shape_joint` to produce the shaped joint output.
4. **Assemble Unit**: Run `assemble_unit` to produce the assembly-station output. This fulfills the target for delivery.
5. **Calibrate Bench**: Run `calibrate_bench` to produce the calibrated fixture output. Required for delivery acceptance.
6. **Tune Unit**: Run `tune_unit` to produce the tuning-station output.
7. **Package Unit**: Run `package_unit` to produce the packaging-station output.
8. **Deliver Product**: Use `deliver` to submit the current product for delivery acceptance and end the work order. Ensure all required outputs are present in available_outputs.

## Cautions
- Ensure all steps are performed in order; missing any prerequisite output scraps the workpiece.
- Monitor work units and remaining calls to avoid overuse.
- Verify available_outputs after each step to confirm successful processing.
- If any output is missing, the product is not qualified, and the workpiece is scrapped.
- The `deliver` tool must be used only when all required outputs are present in available_outputs.