# Product Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for applying tools in a specific sequence to generate and deliver a qualified product, adhering to acceptance criteria.

## Possible Strategies
1. Execute core-forming (form_core) to generate the formed core output.
2. Shape the joint (shape_joint) using the joint-shaping station.
3. Activate the joint (activate_joint) to produce the activated joint output.
4. Assemble the unit (assemble_unit) using the assembly station.
5. Treat the core (treat_core) with the core-treatment station.
6. Tune the unit (tune_unit) at the tuning station.
7. Package the unit (package_unit) using the packaging station.
8. Submit the final product via the deliver tool after all outputs are verified.

## Retrieved Lessons
- **product-delivery-process**: Emphasizes strict sequential execution of tools to meet acceptance criteria.
- **sequential-processing-workflow**: Highlights dependency management between intermediate outputs.

## Execution Checklist
- [ ] Run `form_core` to produce `output:form_core` (requires no prerequisites).
- [ ] Run `shape_joint` to produce `output:shape_joint` (requires `form_core`).
- [ ] Run `activate_joint` to produce `output:activate_joint` (requires `shape_joint`).
- [ ] Run `assemble_unit` to produce `output:assemble_unit` (requires `form_core` and `shape_joint`).
- [ ] Run `treat_core` to produce `output:treat_core` (requires `form_core`).
- [ ] Run `tune_unit` to produce `output:tune_unit` (requires `assemble_unit` and `treat_core`).
- [ ] Run `package_unit` to produce `output:package_unit` (requires all previous outputs).
- [ ] Use `deliver` to submit the final product after all outputs are verified.

## Cautions
- Do not skip any steps in the sequence, as missing prerequisites end the work order permanently.
- Monitor work units closely; each tool use consumes one work unit.
- Verify all outputs are present in `available_outputs` before submission.
- The `deliver` tool must be used only after all required outputs are generated.
- The `inspect` tool can be used to confirm outputs, but it is not part of the mandatory sequence.