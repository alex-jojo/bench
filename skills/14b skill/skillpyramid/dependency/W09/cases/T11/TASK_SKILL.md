# Product Delivery Sequence Planning

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery-workflow for producing and delivering a qualified product when core components are partially preprocessed

## Possible Strategies
Follow sequential prerequisites: validate preprocessed cores, assemble unit, apply tuning, package, and deliver following ordered processing steps

## Retrieved Lessons
- **sequential-prerequisite-fulfillment-for-product-assembly** confirms outputs must be generated in sequence with strict dependencies
- **dependency-w09-r10** establishes that deliver requires treat_core, form_core, calibrate_bench, assemble_unit, tune_unit, and package_unit
- **dependency-w09-r02** validates core preprocessing requirements and submission eligibility checks

## Execution Checklist
1. Confirm starting_stock contains required preprocessed outputs (treat_core and form_core are already present)
2. Execute calibrate_bench to produce output:calibrate_bench (if not already completed)
3. Execute assemble_unit to produce output:assemble_unit (requires form_core)
4. Execute tune_unit to produce output:tune_unit (requires assemble_unit)
5. Execute package_unit to produce output:package_unit (requires tune_unit)
6. Use inspect to verify all required outputs are present in available_outputs
7. Submit via deliver tool when all delivery prerequisites are met

## Cautions
- Avoid repeating completed operations that would scrap the workpiece
- Ensure all assembly prerequisites are met before tuning
- Confirm delivery eligibility through inspection before final submission
- Work units (24 available) must suffice for all required steps
- Submission via deliver requires all outputs in the acceptance rule

Current observations and environment feedback always override this skill.