# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by fulfilling its prerequisites using available resources and sequential processing.

## Possible Strategies
1. Verify shaped joint availability (required for assembly)
2. Shape joint if missing
3. Form core using existing treated core stock
4. Assemble unit with formed core and shaped joint

## Retrieved Lessons
- **dependency-w07-r14**: `assemble_unit` requires `shape_joint` as a prerequisite
- **dependency-w07-r02**: Direct `form_core` execution is possible when `treat_core` is present in starting stock
- **product-delivery-workflow**: Sequential processing dependencies must be respected for successful output production

## Execution Checklist
1. **Check shaped joint availability**: 
   - If `output:shape_joint` is not in `available_outputs`, execute `shape_joint`
2. **Form core**: 
   - Execute `form_core` using the existing `output:treat_core` from starting stock
3. **Assemble unit**: 
   - Run `assemble_unit` with `output:form_core` and `output:shape_joint` as inputs
4. **Verify completion**: 
   - Use `inspect` to confirm `output:assemble_unit` is in `available_outputs`
5. **Submit**: 
   - Use `finish_work_order` to submit the completed assembly-station output

## Cautions
- Ensure all prerequisites are met before processing to avoid `missing_processing_prerequisite` errors
- Do not repeat completed operations or attempt processing with missing prerequisites
- Verify resource availability (work units) before executing each step
- The sequence `shape_joint → form_core → assemble_unit` is critical for success
Current observations and environment feedback always override this skill.