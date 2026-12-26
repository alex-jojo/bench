---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Processing Rules
### Target-specific prerequisites and acceptance
1. **output:treat_core**:
   - Direct execution of `treat_core` suffices if no prior processing exists (W07/R01). No `form_core` or `calibrate_bench` required.
   - If `form_core` is in starting_stock, `treat_core` may still be required (W07/R02).
2. **output:form_core**:
   - Mandatory if absent from starting_stock, even if `treat_core` is present (W07/R02, W07/R08).
   - Requires `output:activate_joint` and `output:shape_joint` (W07/R11 failed without these, though conflict unresolved).

### Prerequisite dependencies
3. **output:shape_joint**:
   - Requires `output:activate_joint` (W07/R04, W07/R12). Failure to execute `activate_joint` first causes irreversible failure (W07/R12).
4. **output:calibrate_bench**:
   - Requires `output:assemble_unit` and `output:shape_joint` (W07/R06). Missing these causes failure (W07/R15).
5. **output:assemble_unit**:
   - Requires `output:form_core`, `output:shape_joint`, and `output:calibrate_bench` (W07/R14). Failure without these causes rejection (W07/R13).
6. **output:tune_unit**:
   - Requires `output:activate_joint`, `output:shape_joint`, and `output:form_core` (W07/R16). Additional unmet dependencies may exist.
7. **output:package_unit**:
   - Requires `output:treat_core` and `output:calibrate_bench` (W07/R17, W07/R18). Failure to meet these causes rejection.

### Delivery acceptance
8. **deliver**:
   - Requires sequential completion of `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` (W07/R08, W07/R09). `form_core` is mandatory even if `treat_core` is in starting_stock (W07/R08).
   - Missing `package_unit` causes rejection (W07/R19, W07/R20).

## Rejected Operations
- **treat_core** without `form_core` is allowed (W07/R13).
- **assemble_unit** without `calibrate_bench` or `shape_joint` fails (W07/R14).
- **calibrate_bench** without `assemble_unit` or `shape_joint` fails (W07/R15).
- **package_unit** without `treat_core` or `calibrate_bench` fails (W07/R17, W07/R18).
- **deliver** without `package_unit` fails (W07/R19, W07/R20).

## Terminal Acceptance
- **finish_work_order** succeeds if target is met (e.g., `output:treat_core` in W07/R01, `output:form_core` in W07/R02).
- **deliver** succeeds only when all five required outputs are completed in sequence (W07/R08, W07/R09).