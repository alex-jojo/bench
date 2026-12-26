---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Target-specific acceptance rules
1. **output:treat_core** is standalone (W05/R01). No prerequisites required.
2. **output:form_core** is mandatory for target 'form_core' even if 'treat_core' exists in starting_stock (W05/R02).
3. **product-vela** acceptance requires: form_core + calibrate_bench + existing treat_core (W05/R06). Assemble_unit is not required (W05/R06).
4. **delivery** requires sequential execution: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit (W05/R09). Starting_stock presence of activate_joint/treat_core does not skip these steps.

### Prerequisite checks
- **activate_joint**: No prerequisites (W05/R03).
- **shape_joint**: Requires activate_joint in starting_stock (W05/R04). Fails without it (W05/R12).
- **calibrate_bench**: Requires form_core output (W05/R15). Fails without it (W05/R15).
- **tune_unit**: Requires sequential completion of shape_joint → assemble_unit → calibrate_bench (W05/R16). Fails without these (W05/R17).
- **package_unit**: Requires tune_unit output (W05/R18). Fails without it (W05/R18).
- **deliver**: Requires package_unit output (W05/R20). Fails without it (W05/R20).

### Conditional processing
- **treat_core** and **form_core** processing is skipped if present in starting_stock (W05/R08). Otherwise, required (W05/R10).
- **delivery** requires all outputs: treated_core, formed_core, shaped_joint, activated_joint, assembled_unit, calibrated_bench, tuned_unit, packaged_unit (W05/R10). Regardless of source (starting_stock or processing).

### Rejected operations
- **form_core** fails without treat_core in starting_stock (W05/R11).
- **assemble_unit** fails without form_core (W05/R13). Fails with treat_core alone (W05/R13).
- **calibrate_bench** fails without form_core (W05/R15).
- **tune_unit** fails without shape_joint → assemble_unit → calibrate_bench (W05/R16, R17).
- **package_unit** fails without tune_unit (W05/R18).
- **deliver** fails without package_unit (W05/R20).

### Terminal acceptance
- **product-vela** requires form_core + calibrate_bench + treat_core (existing). Fails if assemble_unit is executed (W05/R19).
- **delivery** requires all outputs including package_unit (W05/R20). Fails if any step in the sequence is skipped (W05/R09).

### Unresolved conflicts
- **calibrate_bench** prerequisites: Conflicting evidence (W05/R15 requires form_core; W05/R06 shows product-vela accepted with form_core + calibrate_bench but no assemble_unit). Precedence: form_core is a prerequisite for calibrate_bench.
- **product-vela** requirements: W05/R19 rejects finish_work_order despite treat_core + form_core + shape_joint + assemble_unit. Additional outputs (e.g., calibrate_bench) may be required but untested.
