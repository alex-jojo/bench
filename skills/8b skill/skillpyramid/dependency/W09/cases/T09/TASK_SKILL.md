# Product Delivery Workflow with Sequential Tool Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping, calibration, assembly, tuning, and packaging in sequence, with prerequisite validation via inspection.

## Possible Strategies
1. Validate starting stock via inspection to confirm available outputs
2. Execute core formation (form_core) as the foundational step
3. Sequentially process joint shaping (shape_joint), calibration (calibrate_bench), and assembly (assemble_unit)
4. Finalize with tuning (tune_unit) and packaging (package_unit) before delivery
5. Use direct tool execution when prerequisites are confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Always inspect before tool execution to confirm required outputs
- **Sequential Dependency**: Core formation must precede joint shaping, which must precede assembly
- **Final Validation**: Ensure all required outputs (assemble_unit, calibrate_bench, tune_unit, package_unit) are available before delivery
- **Resource Management**: Monitor work units (24 available) for tool execution costs

## Execution Checklist
1. **Inspect** initial state to confirm no pre-existing outputs
2. **Execute form_core** to produce formed core (consumes 1 work unit)
3. **Inspect** to verify form_core output is available
4. **Execute shape_joint** to produce shaped joint (consumes 1 work unit)
5. **Inspect** to confirm shape_joint output
6. **Execute calibrate_bench** to produce calibrated fixture (consumes 1 work unit)
7. **Execute assemble_unit** to produce assembled unit (consumes 1 work unit)
8. **Inspect** to validate assemble_unit output
9. **Execute tune_unit** to finalize tuning (consumes 1 work unit)
10. **Execute package_unit** to prepare for delivery (consumes 1 work unit)
11. **Inspect** final state to confirm all required outputs (assemble_unit, calibrate_bench, tune_unit, package_unit) are available
12. **Deliver** final product using submission tool

## Cautions
- **Prerequisite Failure**: Skipping inspection may cause missing_processing_prerequisite errors
- **Work Unit Limits**: 6 work units will be consumed during core processing steps
- **Order Sensitivity**: Reordering steps like form_core before shape_joint is required for structural integrity
- **Submission Eligibility**: Delivery is only valid when all required outputs are confirmed in available_outputs
- **No Redundancy**: Completed operations cannot be repeated without causing permanent workpiece scrapping