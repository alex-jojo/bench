---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock
- output:treat_core
- output:activate_joint

## Successful Operations
- **output:form_core**: Requires output:treat_core (available in starting_stock)
- **output:shape_joint**: Requires output:activate_joint (must be processed)
- **output:assemble_unit**: Requires output:form_core and output:treat_core
- **output:tune_unit**: Requires output:shape_joint and output:assemble_unit
- **output:calibrate_bench**: Independent of other operations
- **output:package_unit**: Requires output:assemble_unit and output:treat_core

## Acceptance Rules
- **Delivery target**: Requires output:shape_joint, output:assemble_unit, output:calibrate_bench, output:tune_unit, output:package_unit
- **product-vela target**: Requires output:package_unit
- **output:tune_unit**: Requires output:shape_joint, output:assemble_unit, and output:tune_unit (calibrate_bench is optional)

## Terminal Acceptance
- **deliver**: Only succeeds when all delivery target outputs are present
- **finish_work_order**: Only succeeds when target output is present and all acceptance rules are met

## Key Constraints
- **shape_joint** requires **activate_joint** (must be processed)
- **assemble_unit** requires **form_core** (must be processed)
- **tune_unit** requires **assemble_unit** (must be processed)
- **package_unit** requires **assemble_unit** (must be processed)

## Unresolved Dependencies
- **form_core** may require additional inputs not explicitly stated in tool descriptions
- **calibrate_bench** may have dependencies not observed in available outputs

## Supported Exceptions
- **calibrate_bench** is optional for tune_unit acceptance
- **package_unit** may fail due to unobserved system constraints

## Key Observations
- W06/R12: shape_joint failed due to missing activate_joint (must be processed)
- W06/R13: assemble_unit failed due to missing form_core (must be processed)
- W06/R17: tune_unit failed despite available outputs, suggesting missing prerequisites
- W06/R18: package_unit failed despite available outputs, indicating unobserved constraints
