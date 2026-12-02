# Sequential Processing for Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized task schema for executing ordered processing steps to produce a product, ensuring all intermediate outputs are generated before final submission.

## Possible Strategies
Follow the required sequence of core formation, treatment, joint shaping, activation, assembly, tuning, packaging, and final delivery to meet the product acceptance criteria.

## Retrieved Lessons
- **sequential-processing-for-product-manufacturing**: Guides the order of core formation, treatment, joint shaping, activation, assembly, tuning, and packaging.
- **sequential-assembly-process-for-product-manufacturing**: Ensures all intermediate outputs are generated before final submission.
- **sequential-processing-pattern**: Emphasizes the necessity of sequential steps and validation through inspection.

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce the formed core output. This is the first step as no prior processing has been performed.
2. **Treat Core**: Use `treat_core` to generate the treated core output, relying on the formed core from the previous step.
3. **Shape Joint**: Run `shape_joint` to create the shaped joint output, using the treated core as input.
4. **Activate Joint**: Execute `activate_joint` to produce the activated joint output, dependent on the shaped joint from step 3.
5. **Assemble Unit**: Perform `assemble_unit` to generate the assembly-station output, utilizing the activated joint and treated core.
6. **Calibrate Bench**: Run `calibrate_bench` to produce the calibrated fixture output, ensuring alignment for subsequent steps.
7. **Tune Unit**: Execute `tune_unit` to generate the tuning-station output, using the calibrated fixture and assembled unit.
8. **Package Unit**: Use `package_unit` to create the packaging-station output, relying on the tuned unit and calibrated fixture.
9. **Submit for Delivery**: Call `deliver` once all required outputs are present, confirming the product meets acceptance criteria.

## Cautions
- Ensure no step is repeated or skipped; verify all prerequisites are met before proceeding to the next operation. Scrapping occurs if any step is attempted with missing inputs.
- Monitor work units and remaining calls to avoid exceeding limits. Each processing step consumes one work unit.
- If any step fails or is skipped, the workpiece is permanently scrapped, and the order ends.
- The `deliver` tool must be used only when all required outputs are present, as per the acceptance rules.