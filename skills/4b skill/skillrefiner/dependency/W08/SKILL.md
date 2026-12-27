---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting Stock**: output:treat_core, output:activate_joint, output:shape_joint
- **Required Operations**: calibrate_bench → form_core → treat_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit
- **Acceptance Rules**: deliver requires form_core, assemble_unit, calibrate_bench, tune_unit, package_unit; product-nova requires package_unit
- **Prerequisites**: calibrate_bench is mandatory for form_core and shape_joint; assemble_unit requires treat_core, form_core, activate_joint, shape_joint, and calibrate_bench
- **Terminal Acceptance**: submit via deliver when all acceptance rule outputs (form_core, assemble_unit, calibrate_bench, tune_unit, package_unit) are present

## Key Observations
- Trace W08/R05 confirms treat_core → form_core → activate_joint → shape_joint → assemble_unit sequence
- Trace W08/R13 failure highlights assemble_unit requires calibrate_bench
- Trace W08/R16 failure shows tune_unit requires package_unit
- Trace W08/R18 rejection indicates product-nova requires package_unit
- Trace W08/R08 shows calibrate_bench is mandatory but not universally required

## Conflicts Resolved
- W08/R15 failure confirms calibrate_bench is a prerequisite for form_core and shape_joint
- W08/R17 failure indicates package_unit is required for tune_unit
- W08/R19 rejection confirms deliver requires all acceptance rule outputs