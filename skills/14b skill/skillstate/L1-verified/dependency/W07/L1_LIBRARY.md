# L1 Skill Library

## W07-001

Identify missing prerequisites for assembly by correlating available outputs with required inputs, noting that in both R13 and R14, 'assemble_unit' failed due to incomplete processing (e.g., R13 lacked 'output:form_core' despite 'output:shape_joint', while R14 had 'output:form_core' but missing 'output:shape_joint' or 'output:treat_core'). The action 'assemble_unit' consumed 1 work unit and 1 call, resulting in 'candidate_void' status, ending the work order. Pre-call inventory in R13 included ['output:activate_joint', 'output:shape_joint', 'output:treat_core'], but 'output:form_core' was absent; in R14, ['output:activate_joint', 'output:form_core', 'output:treat_core'] were present, yet 'assemble_unit' still failed, suggesting a hidden prerequisite (e.g., 'output:shape_joint' or 'output:tune_unit') was unmet. The hypothesis: 'assemble_unit' requires all outputs from 'form_core', 'treat_core', and 'shape_joint' (or their dependencies), which were not fully present in either case, leading to 'candidate_void' and work order termination.

## W07-002

The action **calibrate_bench** was attempted with work_order_id **w01-suite-W07-training-R15**, but failed with **operation_status: candidate_void** due to **missing_processing_prerequisite**. Pre-call inventory included available outputs: `output:activate_joint`, `output:form_core`, `output:shape_joint`, `output:treat_core`, but none were consumed. Resource costs: 1 call and 1 work unit spent. The work_order_ended flag was set to `true`, and `candidate_voided` became `true`. The required output `output:calibrate_bench` was not produced, and the submission tool `finish_work_order` could not accept the deliverable. The failure likely stemmed from unmet prerequisites (e.g., missing inputs or prior processing steps) despite the tool’s requirement to produce `output:calibrate_bench`. No outputs were added; all pre-call available outputs remained unchanged. The hypothesis: the operation failed because the required inputs for `calibrate_bench` were absent or incompatible with the starting_stock (no prior processing). Immediate_effect: `candidate_void`, with `work_units` reduced to 19 and `remaining_calls` to 27.

## W07-003

The action **form_core** was attempted with work_order_id **w01-suite-W07-training-R11**, but failed due to missing prerequisite inputs. Before the call, available_outputs included **output:activate_joint** and **output:shape_joint**, yet the required input for **form_core** (likely a core material or structure) was absent. The operation status became **candidate_void**, consuming 1 work unit and 1 remaining call. The workpiece was scrapped, and the order ended. Immediate effect: **output:activate_joint** and **output:shape_joint** were removed from available_outputs. Hypothesis: The failure stems from missing the core input required by **form_core**, which was not present in the initial stock or prior processing steps.

## W07-004

The `package_unit` action failed due to missing prerequisites, as the required inputs for packaging were not fully available. In both cases, the `package_unit` tool was called without the necessary processed outputs (e.g., `output:calibrate_bench` in R18 or `output:tune_unit` in R17), leading to a `candidate_void` status. The operation consumed 1 work unit and 1 remaining call, but the workpiece was scrapped due to incomplete dependencies. The required `output:package_unit` could not be produced without prior steps like calibration or tuning, which were absent in the available_outputs. This highlights that the packaging station depends on earlier processing steps (e.g., `calibrate_bench`, `tune_unit`) that were not completed in the provided scenarios.

## W07-005

The action 'shape_joint' was attempted with the required output 'output:shape_joint', but failed due to a missing processing prerequisite. The pre-call inventory included 'output:form_core' and 'output:treat_core', yet the operation status became 'candidate_void', indicating an unmet requirement. The work order ended, work units decreased by 1, and remaining calls dropped by 1. The failure likely stemmed from an unlisted prerequisite not being satisfied, despite available outputs suggesting completion of 'form_core' and presence of 'treat_core'.

## W07-006

The action 'tune_unit' was attempted with work_order_id 'w01-suite-W07-training-R16', targeting 'output:tune_unit'. The operation failed with status 'candidate_void' due to a missing processing prerequisite, as indicated by the terminal cause 'missing_processing_prerequisite'. Pre-call inventory included 'output:treat_core' (from starting_stock) and other available outputs, but the 'tune_unit' tool likely required an unmet dependency (e.g., a missing intermediate output like 'output:form_core' or 'output:assemble_unit'). The workpiece was scrapped, and the work_order_ended became true. The immediate effect removed 'output:tune_unit' from availability (candidate_voided: true) and consumed 1 work unit and 1 remaining call.

## W07-007

The action `activate_joint` consistently produces `output:activate_joint` when executed, adding it to `available_outputs`, decrementing `remaining_calls` by 1, and consuming 1 `work_unit`. This succeeds in all cases where the initial state includes no prior processing (or only pre-existing outputs like `form_core`/`treat_core` in some cases). Prerequisites include the workpiece being available and sufficient `work_units` (≥1). Immediate effect: `output:activate_joint` added, `remaining_calls` and `work_units` reduced. Submission via `finish_work_order` later accepts the output if it meets the target. Hypothesis: `activate_joint` succeeds if the workpiece is unmodified and resources are sufficient, with no conflicting prior operations.

## W07-008

The action `assemble_unit` was executed across multiple work orders, requiring the presence of pre-existing outputs like `output:activate_joint`, `output:form_core`, `output:shape_joint`, and `output:treat_core` in the starting stock. The immediate effect was the addition of `output:assemble_unit` to available outputs, with a cost of 1 remaining call and 1 work unit. All cases confirmed `processing_completed` status, indicating successful execution without irreversible failure. The hypothesis: when the required starting outputs are present and `assemble_unit` has not been previously executed, the operation adds `output:assemble_unit` to available outputs while decrementing resources. No evidence of missing prerequisites or conflicting states was observed.

## W07-009

The action `calibrate_bench` was executed with the argument `work_order_id` bound to the respective work order (e.g., `w01-suite-W07-training-R06`). The immediate effect added `output:calibrate_bench` to `available_outputs`, reduced `work_units` by 1, and decremented `remaining_calls` by 1. Processing completed successfully in all cases, as no prerequisites were missing and resources were sufficient. The hypothesis: `calibrate_bench` succeeds when the workpiece has unspent work units and the operation has not been previously completed, yielding `output:calibrate_bench` and consuming one work unit and call.

## W07-010

The action 'form_core' successfully produces 'output:form_core' when executed, requiring no explicit inputs (as per tool definition) and consuming 1 work unit and 1 remaining call. Prerequisites include available workpiece and sufficient resources (work_units ≥1, remaining_calls ≥1). Immediate effect: adds 'output:form_core' to available_outputs, decrements work_units by 1, and remaining_calls by 1. All cases confirm this outcome without missing inputs or resource exhaustion.

## W07-011

The action `package_unit` was executed with the argument `work_order_id` set to the initial work order ID. This operation successfully added `output:package_unit` to available_outputs, decrementing `remaining_calls` by 1 and `work_units` by 1. The prerequisites included pre-existing outputs like `output:activate_joint`, `output:treat_core`, or `output:shape_joint` (depending on the case), which were confirmed in starting_stock. The hypothesis is that the presence of these foundational outputs enabled `package_unit` to complete, consuming one work unit and call, while the varying starting_stock configurations did not prevent success, suggesting these outputs are sufficient but not strictly required for the operation.

## W07-012

The action 'shape_joint' produces 'output:shape_joint' with no required inputs, consuming 1 work unit and 1 remaining call. Immediate effect: adds 'output:shape_joint' to available_outputs, decrements remaining_calls and work_units by 1. Prerequisites: no inputs needed, but operation must not have been completed before. Evidence shows success in all cases where the tool was called, regardless of other available outputs, as long as resources were sufficient.

## W07-013

The `treat_core` action produces `output:treat_core` when executed on a valid workpiece, consuming one work unit and one remaining call. Prerequisites are implicitly satisfied by the starting stock (no listed processing required for `treat_core`), and the operation succeeds if the workpiece is available. Immediate effects include adding `output:treat_core` to `available_outputs`, reducing `work_units` by 1, and decrementing `remaining_calls` by 1. No inputs are explicitly required for this operation, and failures are not observed in the provided cases.

## W07-014

The `tune_unit` action successfully produces `output:tune_unit` when executed, provided prerequisite outputs like `output:form_core`, `output:treat_core`, and joint-related outputs (`output:activate_joint`, `output:shape_joint`) are present in `available_outputs` from `starting_stock`. This adds `output:tune_unit` to `available_outputs`, consumes 1 work unit, and decrements `remaining_calls` by 1. The operation is processing_completed in all cases, with no failures reported. Prerequisite variations across cases suggest flexibility in required inputs, but core and joint outputs are consistently required. The skill lies in leveraging existing stock to trigger tuning without redundant operations.

## W07-015

The action `deliver` was executed with the argument `work_order_id` set to the respective case identifiers (e.g., `w01-suite-W07-training-R08`). The immediate effect was `publication_accepted`, ending the work order. Pre-call inventory included required outputs like `output:activate_joint`, `output:treat_core`, and `output:shape_joint` (as per `starting_stock`), which satisfied the deliverable’s acceptance rule. No missing inputs or resource depletion were recorded; `work_units` remained unchanged, and `remaining_calls` decreased by 1. The `deliver` tool’s submission concluded the order without failure, confirming the product met delivery criteria. Hypothesis: The presence of all required outputs in `available_outputs` before submission, combined with valid `starting_stock`, enabled successful delivery acceptance.

## W07-016

The action `finish_work_order` with argument `work_order_id: w01-suite-W07-training-R07` was executed after confirming the required output `product-nova` was met. The immediate effect was `publication_accepted`, ending the work order. Pre-call inventory included `output:form_core`, `output:treat_core`, and other available outputs. No resources were consumed, but `remaining_calls` decreased by 1, and `work_order_ended` was set to true. The submission tool `finish_work_order` correctly accepted the deliverable, with all prerequisites satisfied via starting_stock and prior processing.

## W07-017

The rejection of `deliver` occurred because required outputs (`assemble_unit`, `package_unit`, `tune_unit`) were missing from available_outputs at submission. Counterexamples confirm `deliver` succeeds only when all three are present. Pre-call inventory must include these exact outputs for acceptance. Uncertainty remains about potential additional prerequisites not observed in this data, but the evidence definitively identifies these three as critical. Inventory checks before submission and cross-referencing with accepted deliveries validate their necessity.

## W07-018

The failure of `finish_work_order` targeting `product-nova` despite available outputs like `output:activate_joint` and `output:treat_core` suggests incomplete required outputs. A counterexample shows acceptance when `output:tune_unit` is present, implying it may be a required prerequisite. However, the original rejection indicates a missing component (possibly `output:tune_unit` or another unlisted output) was necessary. The uncertainty lies in whether all explicitly listed outputs are sufficient or if an additional unmentioned output is required. The revised rule must account for the presence of all explicitly named required outputs, with unresolved ambiguity about unobserved dependencies.
