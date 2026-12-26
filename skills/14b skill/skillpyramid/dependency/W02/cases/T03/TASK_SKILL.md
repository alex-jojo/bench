# Product-Nova Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova using pre-existing treated core, activated joint, and formed core outputs while minimizing calls and work unit consumption.

## Possible Strategies
Leverage existing starting_stock (treated core, activated joint, formed core) to execute minimal required processing steps: shape_joint → calibrate_bench → assemble_unit → tune_unit → finish_work_order.

## Retrieved Lessons
- **dependency-w02-r07**: Validated sequence for product-nova assembly requires shape_joint after activate_joint, followed by assemble_unit and tune_unit.
- **dependency-w02-r10**: Confirmed that treat_core and form_core are prerequisites for downstream operations but may already be present in starting_stock.
- **dependency-w02-r04**: Emphasized prerequisite validation for shape_joint execution using validate-prerequisites.

## Execution Checklist
1. **Inspect** available_outputs to confirm `output:activate_joint` and `output:form_core` are present (already in starting_stock)
2. **Execute shape_joint** (requires `output:activate_joint`) to produce `output:shape_joint`:
   - Use `validate-prerequisites` before execution
   - Confirm output availability via inspection
3. **Execute calibrate_bench** (no declared inputs) to produce `output:calibrate_bench`:
   - Use `validate-prerequisites` before execution
   - Confirm output availability via inspection
4. **Execute assemble_unit** (requires `output:shape_joint` and `output:calibrate_bench`) to produce `output:assemble_unit`:
   - Use `validate-prerequisites` before execution
   - Confirm output availability via inspection
5. **Execute tune_unit** (requires `output:assemble_unit`) to produce `output:tune_unit`:
   - Use `validate-prerequisites` before execution
   - Confirm output availability via inspection
6. **Submit via finish_work_order** after all required outputs are available

## Cautions
- Avoid redundant processing of already-present outputs (treated core, activated joint, formed core)
- Verify work unit availability (24 available) before executing new operations
- Repeating a completed operation will permanently scrap the workpiece
- Always validate prerequisites before executing any tool

Current observations and environment feedback always override this skill.