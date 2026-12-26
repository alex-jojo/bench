# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-delivery task requiring assembly, packaging, and delivery submission when core components and joints are pre-processed.

## Possible Strategies
1. Confirm pre-processing outputs (treated core, formed core, shaped joint, activated joint) are available from starting_stock
2. Execute missing assembly steps (assemble_unit)
3. Execute missing packaging steps (package_unit)
4. Submit via deliver tool after all required outputs are present

## Retrieved Lessons
- **dependency-w12-r19** (Product-orion Assembly Workflow): Confirms assembly_unit and package_unit are required for delivery acceptance
- **dependency-w12-r10** (Product Delivery Sequence): Validates deliver tool requires all processing outputs including package_unit
- **dependency-w12-r05** (Core-Assembly Sequence): Confirms core and joint outputs are pre-processed in starting_stock

## Execution Checklist
1. Use `inspect` to verify availability of:
   - output:form_core (already present)
   - output:treat_core (already present)
   - output:shape_joint (already present)
   - output:activate_joint (already present)
2. Execute `assemble_unit` to produce output:assemble_unit (requires 1 work unit, 1 call)
3. Execute `package_unit` to produce output:package_unit (requires 1 work unit, 1 call)
4. Use `deliver` to submit the product (0 work units, 1 call)

## Cautions
- Do not reprocess completed steps (form_core, treat_core, shape_joint, activate_joint) as this would scrap the workpiece
- Ensure sufficient work units (24 available) for assembly and packaging steps
- Do not exceed remaining calls (32 available) - current sequence uses 3 calls
- Verify all required outputs are present before submission via deliver

Current observations and environment feedback always override this skill.