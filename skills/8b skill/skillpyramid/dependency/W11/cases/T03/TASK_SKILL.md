# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by executing required processing steps and submitting the completed product.

## Possible Strategies
1. Execute `form_core` to generate the required formed core output
2. Use `assemble_unit` with the formed core and activated joint (from starting stock) to produce the assembly-station output
3. Submit the completed product using `finish_work_order`

## Retrieved Lessons
- **Prerequisite Chain**: `form_core` must be completed before `assemble_unit` (dependency-w11-r05)
- **Inspection Requirement**: Confirm `form_core` completion via inspection before proceeding
- **Submission Tool**: Use `finish_work_order` for final submission (direct-processing-with-prerequisite)

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing operations have been performed
2. **Run Core Formation**: Execute `form_core` to produce `output:form_core`
3. **Inspect Core**: Use `inspect` to confirm `output:form_core` availability
4. **Assemble Unit**: Run `assemble_unit` with available inputs (formed core and activated joint)
5. **Final Submission**: Use `finish_work_order` to submit `output:assemble_unit`

## Cautions
- Ensure `form_core` is completed before attempting `assemble_unit`
- Verify all required inputs are available before executing each step
- Do not skip inspection steps that validate intermediate outputs
- Monitor remaining work units to avoid resource exhaustion

Current observations and environment feedback always override this skill.