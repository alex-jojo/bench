# Product Delivery with Preexisting Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product when the treated core is already present in starting_stock, following sequential processing steps to meet delivery requirements.

## Possible Strategies
1. Execute form_core to produce formed core from the preexisting treated core
2. Shape joint using formed core
3. Assemble unit with formed core and shaped joint
4. Tune assembled unit for quality
5. Package final product
6. Submit for delivery using deliver tool

## Retrieved Lessons
- **dependency-w06-r02**: Form core directly from treated core when available
- **dependency-w06-r10**: Sequential processing requires form_core → shape_joint → assemble_unit → tune_unit → package_unit → deliver
- **dependency-w06-r08**: Direct tool execution is valid when prerequisites are met in starting_stock
- **dependency-w06-r17**: Tuning-station output requires all prior steps to be completed

## Execution Checklist
1. **Confirm treated core availability** (already present in starting_stock)
2. **Run form_core** (requires treated_core input, produces formed_core output)
3. **Run shape_joint** (requires formed_core input, produces shaped_joint output)
4. **Run assemble_unit** (requires formed_core and shaped_joint inputs, produces assemble_unit output)
5. **Run tune_unit** (requires assemble_unit input, produces tune_unit output)
6. **Run package_unit** (requires all prior outputs, produces package_unit output)
7. **Run deliver** (requires all outputs from acceptance rule, submits delivered product)

## Cautions
- Do not repeat form_core after success (single-use processing)
- Ensure all intermediate outputs are available before proceeding to next step
- Verify work_units and remaining_calls before each processing step
- Use inspect to confirm availability of outputs after each operation
- Cannot skip assemble_unit or tune_unit as they are required for delivery acceptance
- Submission via deliver tool is only valid when all required outputs are present