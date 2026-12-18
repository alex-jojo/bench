# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing core formation, joint shaping, unit assembly, tuning, and packaging using pre-existing activated joint and treated core outputs.

## Possible Strategies
1. Execute form_core after confirming treat_core is available (already present in starting stock)
2. Produce shaped joint from activated joint
3. Assemble unit using formed core and shaped joint
4. Tune assembled unit
5. Package final product for submission

## Retrieved Lessons
- Use direct-tool-execution pattern for form_core, shape_joint, and assemble_unit (dependency-w09-r18)
- Ensure treat_core precedes form_core (dependency-w09-r11)
- Verify all prerequisites via inspect before executing tools (dependency-w09-r12)

## Execution Checklist
1. **Inspect** workpiece to confirm:
   - `output:treat_core` (already present)
   - `output:activate_joint` (already present)
   - Remaining work units (24) and calls (32)

2. **Execute form_core** to produce `output:form_core`:
   - Requires: `output:treat_core` (confirmed)
   - Consumes 1 work unit

3. **Execute shape_joint** to produce `output:shape_joint`:
   - Requires: `output:activate_joint` (confirmed)
   - Consumes 1 work unit

4. **Execute assemble_unit** to produce `output:assemble_unit`:
   - Requires: `output:form_core` (from step 2) and `output:shape_joint` (from step 3)
   - Consumes 1 work unit

5. **Execute tune_unit** to produce `output:tune_unit`:
   - Requires: `output:assemble_unit` (from step 4)
   - Consumes 1 work unit

6. **Execute package_unit** to produce `output:package_unit`:
   - Requires: `output:tune_unit` (from step 5)
   - Consumes 1 work unit

7. **Submit** via `finish_work_order` when all required outputs are available:
   - Required outputs: `output:package_unit`

## Cautions
- Do not execute form_core without confirming treat_core is available
- Verify all prerequisites via inspect before each tool execution
- Monitor work unit consumption (max 24 units available)
- Ensure all required outputs are in available_outputs before submission
- Avoid repeating operations to prevent missing_processing_prerequisite errors

Current observations and environment feedback always override this skill.