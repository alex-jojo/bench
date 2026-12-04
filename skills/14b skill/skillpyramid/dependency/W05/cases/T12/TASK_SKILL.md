# Product-Vela Assembly Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-with-prerequisite-validation for product-vela, ensuring all required outputs are generated and validated before submission.

## Possible Strategies
1. Validate prerequisites using core-formation-prerequisite-validation before executing any core operation
2. Execute missing processing steps in sequence: form_core → shape_joint → assemble_unit
3. Use inspect to confirm availability of all required outputs
4. Submit via finish_work_order only after validation

## Retrieved Lessons
- **dependency-w05-r19** confirms that treat_core, form_core, shape_joint, and assemble_unit are required steps for product-vela, but their completion alone is insufficient for acceptance
- **dependency-w05-r12** establishes that activate_joint is a prerequisite for shape_joint, which is already satisfied by starting_stock
- **dependency-w05-r06** requires explicit validation of output availability via inspect before submission

## Execution Checklist
1. **Validate prerequisites** using core-formation-prerequisite-validation before executing any new operations
2. **Execute form_core** if not already present in available_outputs (requires treat_core as input, which is in starting_stock)
3. **Execute shape_joint** (requires activate_joint from starting_stock)
4. **Execute assemble_unit** (requires shape_joint output)
5. **Inspect** to confirm availability of form_core, shape_joint, and assemble_unit outputs
6. **Submit** via finish_work_order only after all required outputs are validated

## Cautions
- Repeating completed operations will scrap the workpiece
- Ensure work_units are sufficient for required steps (current work_units: 24)
- Validate all prerequisites before submission - previous failed attempts indicate missing validation steps
- Do not skip inspect step before final submission

Current observations and environment feedback always override this skill.