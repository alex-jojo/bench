# Product Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by executing core formation, joint shaping, assembly, calibration, tuning, and packaging operations using pre-existing treated core and activated joint from starting stock.

## Possible Strategies
1. Execute joint shaping using pre-existing activated joint
2. Form core (required for assembly)
3. Assemble unit using shaped joint and formed core
4. Calibrate bench (independent operation)
5. Tune unit with assembled component and calibration
6. Package final product
7. Submit completed product-vela

## Retrieved Lessons
- **Dependency Chain**: Must follow sequential processing order to meet product-vela acceptance criteria (dependency-w05-r08)
- **Core Formation**: Requires form_core operation despite pre-existing treated core (dependency-w05-r05)
- **Joint Shaping**: Must occur before assembly (dependency-w05-r04)
- **Submission Requirements**: Final submission requires all processing outputs (dependency-w05-r08)

## Execution Checklist
1. **Shape Joint**:
   - Input: `output:activate_joint` (from starting stock)
   - Tool: `shape_joint`
   - Output: `output:shape_joint`
   - Work Units: 1

2. **Form Core**:
   - Input: None (not in starting stock)
   - Tool: `form_core`
   - Output: `output:form_core`
   - Work Units: 1

3. **Assemble Unit**:
   - Inputs: `output:shape_joint` (from step 1), `output:form_core` (from step 2)
   - Tool: `assemble_unit`
   - Output: `output:assemble_unit`
   - Work Units: 1

4. **Calibrate Bench**:
   - Input: None (independent)
   - Tool: `calibrate_bench`
   - Output: `output:calibrate_bench`
   - Work Units: 1

5. **Tune Unit**:
   - Inputs: `output:assemble_unit` (from step 3), `output:calibrate_bench` (from step 4)
   - Tool: `tune_unit`
   - Output: `output:tune_unit`
   - Work Units: 1

6. **Package Unit**:
   - Inputs: All prior outputs
   - Tool: `package_unit`
   - Output: `output:package_unit`
   - Work Units: 1

7. **Submit Product**:
   - Tool: `finish_work_order`
   - Requires: All outputs from steps 1-6
   - Work Units: 0

## Cautions
- **Sequential Dependency**: Must complete all prior steps before proceeding to next
- **Resource Constraints**: Total 6 work units required (within 24 available)
- **Submission Validation**: Ensure all required outputs are available before using `finish_work_order`
- **No Parallel Processing**: Operations must follow dependency chain
- **Prerequisite Check**: Verify `output:form_core` is produced before assembly
Current observations and environment feedback always override this skill.