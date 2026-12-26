# Product Delivery Qualification Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery qualification when starting with a pre-activated joint output (output:activate_joint), requiring full processing chain completion.

## Possible Strategies
1. Confirm required processing steps via inspection
2. Execute missing core and unit operations in dependency order
3. Package completed product
4. Submit for delivery acceptance using deliver tool

## Retrieved Lessons
- **Product Delivery Workflow**: Delivery requires full processing chain completion including form_core, treat_core, assemble_unit, calibrate_bench, tune_unit, and package_unit (dependency-w07-r08)
- **Sequential Product Assembly**: Core treatment (treat_core) must precede core formation (form_core), and joint shaping (shape_joint) must precede activation (sequential-product-assembly-delivery)
- **Product-Nova Assembly**: Activate_joint requires shape_joint as prerequisite (dependency-w07-r07)

## Execution Checklist
1. **Inspect** available_outputs to confirm:
   - output:activate_joint is present (per starting_stock)
   - output:form_core, output:treat_core, output:assemble_unit, output:calibrate_bench, output:tune_unit, output:package_unit are NOT present

2. **Form core** (form_core) using core-forming station
   - Requires no inputs
   - Consumes 1 work unit

3. **Treat core** (treat_core) using core-treatment station
   - Requires output:form_core
   - Consumes 1 work unit

4. **Assemble unit** (assemble_unit) using assembly station
   - Requires output:treat_core and output:activate_joint
   - Consumes 1 work unit

5. **Calibrate bench** (calibrate_bench) using fixture calibration
   - Requires output:assemble_unit
   - Consumes 1 work unit

6. **Tune unit** (tune_unit) using tuning station
   - Requires output:calibrate_bench
   - Consumes 1 work unit

7. **Package unit** (package_unit) using packaging station
   - Requires output:tune_unit
   - Consumes 1 work unit

8. **Deliver** product using deliver tool
   - Requires all outputs: form_core, treat_core, assemble_unit, calibrate_bench, tune_unit, package_unit, and existing activate_joint
   - No work unit cost

## Cautions
- Avoid repeating completed operations (permanently scraps workpiece)
- Verify resource constraints before processing (work_units ≥ 6 required for full chain)
- Ensure all acceptance rules are met before delivery (inspect available_outputs before final submission)
- Do not skip calibrate_bench or package_unit even if not explicitly required in some contexts

Current observations and environment feedback always override this skill.