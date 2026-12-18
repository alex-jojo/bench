# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping/activation, unit assembly, packaging, and delivery in sequence using available starting stock and work units.

## Possible Strategies
1. Execute core formation (`form_core`) to generate the required formed core output.
2. Shape and activate joints (`shape_joint`, `activate_joint`) to prepare functional components.
3. Assemble the unit (`assemble_unit`) using the formed core, treated core, and calibrated fixture.
4. Package the final product (`package_unit`) as a mandatory final step.
5. Submit the product for delivery acceptance using the `deliver` tool.

## Retrieved Lessons
- **Mandatory Packaging**: Packaging (`package_unit`) must precede delivery (`deliver`) to satisfy acceptance rules.
- **Sequential Dependencies**: Core formation (`form_core`) and joint activation (`shape_joint`, `activate_joint`) must precede assembly (`assemble_unit`).
- **Starting Stock Utilization**: Leverage pre-existing `treat_core`, `calibrate_bench`, and `tune_unit` outputs to avoid redundant processing.

## Execution Checklist
1. **Form Core**: Run `form_core` (no prerequisites; produces `output:form_core`).  
   - *Check*: Ensure `form_core` is completed before proceeding.  
2. **Shape Joint**: Run `shape_joint` (no prerequisites; produces `output:shape_joint`).  
   - *Check*: Confirm `shape_joint` output is available.  
3. **Activate Joint**: Run `activate_joint` (no prerequisites; produces `output:activate_joint`).  
   - *Check*: Verify `activate_joint` output is completed.  
4. **Assemble Unit**: Run `assemble_unit` requiring `form_core`, `treat_core`, and `calibrate_bench` (all available from starting stock).  
   - *Check*: Ensure all inputs for `assemble_unit` are present.  
5. **Package Unit**: Run `package_unit` (requires `assemble_unit` output).  
   - *Check*: Confirm `package_unit` is executed before delivery.  
6. **Deliver**: Submit via `deliver` tool with all required outputs and starting stock.  
   - *Check*: Validate all outputs are available in `available_outputs` before submission.

## Cautions
- **Resource Limits**: Monitor work units (24 available) and remaining calls (32) to avoid premature exhaustion.  
- **Prerequisite Order**: Do not skip steps; all prior outputs must be completed before dependent operations.  
- **Starting Stock**: The `treat_core` and `calibrate_bench` outputs are already present but must still be validated as inputs for `assemble_unit`.  
- **Delivery Failure**: If `package_unit` is omitted, delivery will fail with `publication_rejected`.  

Current observations and environment feedback always override this skill.