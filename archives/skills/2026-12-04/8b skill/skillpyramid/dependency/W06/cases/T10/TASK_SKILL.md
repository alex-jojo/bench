# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a product delivery task by sequentially processing the treated core through joint shaping, assembly, calibration, tuning, and packaging before final delivery.

## Possible Strategies
1. Reuse the pre-existing treated core from starting stock
2. Execute joint shaping and activation to create required components
3. Assemble unit using core and joint components
4. Calibrate bench and tune assembled unit
5. Package final product
6. Submit for delivery using required outputs

## Retrieved Lessons
- **dependency-w06-r08**: Requires sequential processing with shaped joint as prerequisite for assembly
- **dependency-w06-r09**: Emphasizes joint shaping before assembly and calibration as critical prerequisites
- **dependency-w06-r01**: Confirms treated core can be used directly for core treatment
- **dependency-w06-r11**: Highlights treat_core as prerequisite for form_core (though not needed here)

## Execution Checklist
1. **Shape Joint**: 
   - Input: `output:activate_joint` (available from starting stock)
   - Action: `shape_joint` (produces `output:shape_joint`)
2. **Assemble Unit**: 
   - Inputs: `output:shape_joint` (from step 1) + `output:activate_joint` (starting stock)
   - Action: `assemble_unit` (produces `output:assemble_unit`)
3. **Calibrate Bench**: 
   - Input: None (not in starting stock)
   - Action: `calibrate_bench` (produces `output:calibrate_bench`)
4. **Tune Unit**: 
   - Inputs: `output:assemble_unit` (from step 2) + `output:calibrate_bench` (from step 3)
   - Action: `tune_unit` (produces `output:tune_unit`)
5. **Package Unit**: 
   - Inputs: All prior outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`) + starting stock items
   - Action: `package_unit` (produces `output:package_unit`)
6. **Deliver**: 
   - Inputs: All outputs from steps 1-5 + starting stock items
   - Action: `deliver` (requires all outputs in acceptance rule)

## Cautions
- Ensure all prerequisite outputs are available before executing each step
- Do not repeat completed operations - this will scrap the workpiece
- Verify `available_outputs` after each step using `inspect` tool
- This sequence consumes 5 work units (1 per step) from initial 24, leaving sufficient resources
- Final delivery requires all outputs listed in the acceptance rule
Current observations and environment feedback always override this skill.