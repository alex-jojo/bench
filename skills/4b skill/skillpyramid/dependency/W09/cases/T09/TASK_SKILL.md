# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for producing and delivering a qualified product through core processing, joint shaping, assembly, and final delivery.

## Possible Strategies
Follow the product-processing-workflow pattern by sequentially processing the core (form_core → treat_core → shape_joint → activate_joint), assembling the unit (assemble_unit), packaging (package_unit), and finally delivering the product.

## Retrieved Lessons
- **product-processing-workflow**: Sequential core processing and delivery with interdependent steps.
- **sequential-core-processing-workflow**: Interdependent step ordering for core treatment, forming, and assembly.
- **dependency-w09-r05**: Form_core and assemble_unit are sufficient for product delivery when treated_core is pre-supplied.
- **dependency-w09-r04**: Shape_joint is directly applicable when activated_joint is available.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce the formed core output.  
2. **Treat Core**: Run `treat_core` to prepare the core for assembly.  
3. **Shape Joint**: Run `shape_joint` to produce the shaped joint output (requires activated_joint from `activate_joint`).  
4. **Activate Joint**: Run `activate_joint` to generate the activated joint output.  
5. **Assemble Unit**: Run `assemble_unit` to combine core and joint components.  
6. **Package Unit**: Run `package_unit` to package the completed unit.  
7. **Deliver Product**: Submit the product via `deliver` when all required outputs are available.  

**Note**: Ensure all steps are executed in sequence, as missing prerequisites will render the product unqualified. Work units and calls must be managed efficiently to avoid resource exhaustion.

## Cautions
- Missing any processing step (e.g., `form_core`, `assemble_unit`) will permanently scrap the workpiece.  
- `shape_joint` requires `activated_joint` from `activate_joint` to be available.  
- `deliver` can only be used once all acceptance criteria (outputs from required rules) are met.  
- Resource constraints (work_units, calls) must be tracked to avoid premature failure.  
- If `treat_core` or `calibrate_bench` are not required, they may be skipped, but this depends on acceptance rules.  

Current observations and environment feedback always override this skill.