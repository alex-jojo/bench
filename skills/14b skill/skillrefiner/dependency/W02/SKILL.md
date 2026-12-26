---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Starting Stock Requirements
- **treat_core**: Required as prerequisite for form_core (W02/R02, W02/R09). Available in starting_stock or via prior processing.
- **shape_joint**: Required for delivery/product-luma if not in starting_stock (W02/R08). Generated via shape_joint after activate_joint.
- **calibrate_bench**: Required before assemble_unit for product-luma/delivery (W02/R05, W02/R08). Can be executed directly if target is output:calibrate_bench.

## Tool Prerequisites and Outputs
### Direct Execution (No Prerequisites)
- **treat_core**: Produces output:treat_core (W02/R01).
- **calibrate_bench**: Produces output:calibrate_bench (W02/R06).
- **activate_joint**: Produces output:activate_joint (W02/R03).

### Sequential Dependencies
- **shape_joint**: Requires output:activate_joint (W02/R04). Produces output:shape_joint.
- **form_core**: Requires output:treat_core (W02/R02, W02/R09). Produces output:form_core.
- **assemble_unit**: Requires output:form_core (W02/R13, W02/R14). Produces output:assemble_unit.
- **tune_unit**: Requires output:assemble_unit (W02/R16, W02/R19). Produces output:tune_unit.
- **package_unit**: Requires output:tune_unit (W02/R17, W02/R20). Produces output:package_unit.
- **deliver**: Requires output:package_unit (W02/R20). Ends order.

## Target-Specific Acceptance Rules
### product-luma
- Required outputs: treat_core, form_core, calibrate_bench, shape_joint, assemble_unit (W02/R05, W02/R18). **Excludes** package_unit/tune_unit (W02/R18: 4/5 outputs completed but rejected).
- Processing order: calibrate_bench → assemble_unit (W02/R05). shape_joint must be generated if not in starting_stock (W02/R08).

### product-nova
- Required outputs: treat_core, form_core, calibrate_bench, activate_joint, shape_joint, assemble_unit, tune_unit (W02/R10, W02/R07). All must be present (W02/R19: missing package_unit/tune_unit rejected submission).
- Processing order: activate_joint → shape_joint → assemble_unit → tune_unit (W02/R07, W02/R10). treat_core, form_core, calibrate_bench can be in any order before activate_joint (W02/R10).

### delivery
- Required outputs: treat_core, form_core, calibrate_bench, activate_joint, shape_joint, assemble_unit, tune_unit, package_unit (W02/R08, W02/R20). **Excludes** product-luma-specific outputs.
- Processing order: calibrate_bench → assemble_unit → tune_unit → package_unit → deliver (W02/R08, W02/R17).

## Rejected Operations
- **form_core** fails if treat_core is missing (W02/R11, W02/R15).
- **shape_joint** fails if activate_joint is missing (W02/R12).
- **assemble_unit** fails if form_core is missing (W02/R13, W02/R14).
- **tune_unit** fails if assemble_unit is missing (W02/R16).
- **package_unit** fails if tune_unit is missing (W02/R17).
- **deliver** fails if package_unit is missing (W02/R20).

## Terminal Acceptance
- **finish_work_order**: Accepts product-luma (W02/R05) or product-nova (W02/R10) if all required outputs are present.
- **deliver**: Accepts delivery target if all required outputs are present (W02/R08).

## Unresolved Branches
- No explicit rule for **treat_core** prerequisites when target is not output:treat_core (e.g., if form_core is target but treat_core is missing).
- No explicit rule for **package_unit** prerequisites when target is not delivery (e.g., product-nova requires package_unit? W02/R19 contradicts this).