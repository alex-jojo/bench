

## Order Rule: processing_sequence
Precedence: activate_joint → shape_joint → form_core → calibrate_bench → assemble_unit → tune_unit → deliver
Enforced: operations must follow this order to satisfy prerequisites

## form_core dependency
- **Operation**: form_core
- **Inputs**: output:treat_core (starting stock)
- **Output**: output:form_core
- **Acceptance**: All inputs must be available before execution.

## shape_joint dependency
- **Operation**: shape_joint
- **Inputs**: output:activate_joint (starting stock)
- **Output**: output:shape_joint
- **Acceptance**: All inputs must be available before execution.

## Dependency Rule: calibrate_bench
Requires: output:form_core
Produced by: form_core
Acceptance: form_core must be available before executing calibrate_bench
