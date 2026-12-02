# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-luma using pre-existing core and joint components, executing missing processing steps and submitting the completed product.

## Possible Strategies
1. Confirm pre-existing treated_core, activated_joint, and formed_core are available from starting_stock
2. Execute missing processing steps: shape_joint and assemble_unit
3. Verify all required outputs are complete via inspection
4. Submit completed product-luma using finish_work_order

## Retrieved Lessons
- **dependency-w01-r05**: Sequential processing requires form_core → activate_joint → shape_joint → assemble_unit → finish_work_order, but starting_stock already provides form_core and activate_joint
- **direct-single-output-processing**: Execute tools for single outputs without prerequisites (shape_joint, assemble_unit)
- **dependency-w01-r07**: Assemble product using core/joint operations with sequential tool execution

## Execution Checklist
1. **Confirm Pre-Existing Outputs**: 
   - Verify `treated_core`, `activated_joint`, and `formed_core` are present in starting_stock
2. **Process Missing Components**:
   - Run `shape_joint` to produce shaped joint (no prerequisites required)
   - Run `assemble_unit` to produce assembly-station output (no prerequisites required)
3. **Verify Completion**:
   - Use `inspect` to confirm `shape_joint` and `assemble_unit` outputs are available in `available_outputs`
4. **Submit Product**:
   - Execute `finish_work_order` to submit completed product-luma

## Cautions
- Ensure no missing prerequisites for `shape_joint` or `assemble_unit` (none required)
- Use `finish_work_order` for submission, not `deliver` (as per task instruction)
- Inspect after each processing step to verify output availability
- Do not repeat completed operations or attempt processing with missing prerequisites

Current observations and environment feedback always override this skill.