# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery workflow for producing and delivering a qualified product when treated core, tuning-station output, and calibrated fixture are already present in the starting stock.  

## Possible Strategies  
Leverage existing treated core, tuning-station output, and calibrated fixture as base components. Execute minimal required assembly and packaging steps (activate_joint → shape_joint → assemble_unit → package_unit) to fulfill acceptance rules, then submit via deliver tool.  

## Retrieved Lessons  
- **product-assembly-workflow**: Sequential processing pattern for core/joint assembly and delivery (activate_joint → shape_joint → assemble_unit → package_unit → deliver).  
- **dependency-w04-r07**: Confirmed `output:calibrate_bench` is a prerequisite for `tune_unit` but already present in starting stock.  
- **dependency-w04-r06**: `calibrate_bench` produces its output directly with no prerequisites—already satisfied.  
- **dependency-w04-r10**: Assemble_unit and package_unit are required for delivery, even if other outputs are pre-existing.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `output:treat_core`, `output:tune_unit`, and `output:calibrate_bench` are present (per initial observation).  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (required for shape_joint).  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (required for assemble_unit).  
4. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (core assembly step).  
5. **Package Unit**: Run `package_unit` to produce `output:package_unit` (final preparation for delivery).  
6. **Inspect**: Use `inspect` to confirm all required outputs (`output:assemble_unit`, `output:package_unit`, and pre-existing components) are present in `available_outputs`.  
7. **Deliver**: Submit via `deliver` tool when all acceptance rules are satisfied.  

## Cautions  
- Avoid reprocessing already-present outputs (e.g., `treat_core`, `tune_unit`, `calibrate_bench`).  
- Ensure work_units are sufficient for remaining steps (current: 24 units; steps require 5 operations).  
- Maintain order independence between non-dependent operations (e.g., `inspect` can be used at any point to validate progress).  
- If `inspect` reveals missing prerequisites, adjust sequence or abort to prevent scrapping the workpiece.  

Current observations and environment feedback always override this skill.