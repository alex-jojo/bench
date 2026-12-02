# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core/joint preparation, assembly, tuning, packaging, and delivery using available tools and starting stock.

## Possible Strategies
1. Validate starting stock (activated joint present)
2. Produce shaped joint from activated joint
3. Form and treat core
4. Calibrate bench
5. Assemble unit
6. Tune unit
7. Package unit
8. Deliver final product

## Retrieved Lessons
- Use `shape_joint` directly on available `activated_joint` (dependency-w07-r04)
- Execute core preparation (`form_core`, `treat_core`) as prerequisites (dependency-w07-r19)
- Include calibration (`calibrate_bench`) and tuning (`tune_unit`) for quality (product-nova-acceptance)
- Package final product before delivery (dependency-w07-r09)

## Execution Checklist
1. **Confirm activated joint availability** via `inspect` (starting_stock guarantees this)
2. **Run shape_joint** to produce shaped joint output
3. **Run form_core** to create formed core
4. **Run treat_core** on formed core
5. **Run calibrate_bench** for fixture calibration
6. **Run assemble_unit** with core/joint outputs
7. **Run tune_unit** for final adjustments
8. **Run package_unit** to prepare for delivery
9. **Use deliver** tool to submit completed product

## Cautions
- Verify all prerequisites via `inspect` before each operation
- Monitor work units (24 available) and remaining calls (32)
- Avoid repeating completed operations
- Ensure all required outputs are available before final delivery
- Use `deliver` tool as specified in submission_tool