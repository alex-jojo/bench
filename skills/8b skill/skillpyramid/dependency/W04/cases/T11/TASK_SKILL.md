# Product Delivery Sequence with Core-Joint Integration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-existing treated core, activated joint, and formed core outputs while respecting resource constraints.

## Possible Strategies
1. Use pre-existing core/joint outputs to minimize redundant processing
2. Sequentially execute assembly, tuning, and packaging operations
3. Submit final product via deliver tool after verifying all required outputs

## Retrieved Lessons
- **Core-Joint Integration**: Pre-existing treated_core, activated_joint, and formed_core eliminate the need for core-preparation-sequence (dependency-w04-r08, dependency-w04-r10)
- **Delivery Requirements**: Must include all outputs except calibrated fixture (dependency-w04-r20)
- **Resource Management**: Monitor work_units (starting at 24) and remaining_calls (32)

## Execution Checklist
1. **Confirm Pre-Existing Outputs**: 
   - Verify `treat_core`, `activate_joint`, and `form_core` are present via `inspect`
   - Check `work_units` ≥ 24 and `remaining_calls` ≥ 32

2. **Execute Assembly**:
   - Run `assemble_unit` using `form_core` and `activate_joint` (cost: 1 work unit)
   - Confirm `output:assemble_unit` via `inspect`

3. **Perform Tuning**:
   - Run `tune_unit` (cost: 1 work unit)
   - Confirm `output:tune_unit` via `inspect`

4. **Package Unit**:
   - Run `package_unit` (cost: 1 work unit)
   - Confirm `output:package_unit` via `inspect`

5. **Final Submission**:
   - Run `deliver` to submit product (cost: 0 work units)
   - Verify `available_outputs` includes all required outputs except `calibrate_bench`

## Cautions
- **Resource Limits**: Ensure `work_units` ≥ 24 before starting (3 operations × 1 work unit = 3 units used)
- **Output Verification**: Always inspect after each operation to confirm success
- **No Redundant Processing**: Do not re-execute `treat_core`, `form_core`, or `activate_joint` as they are pre-existing
- **Submission Requirements**: Must include `assemble_unit`, `tune_unit`, and `package_unit` outputs for delivery acceptance

Current observations and environment feedback always override this skill.