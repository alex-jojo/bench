# L1 Skill Library

## W11-001

The failure of `assemble_unit` with `candidate_void` status is not consistently explained by missing prerequisites, as counterexamples show `output:treat_core` was available in most cases. The tool's required inputs are unspecified, making it impossible to confirm if any were absent. While the hypothesis suggests a missing input, available outputs in counterexamples contradict this, leaving the exact cause uncertain. The failure might instead relate to unlisted dependencies, resource limits, or work order constraints, but insufficient data prevents definitive conclusions about required inputs or their absence.

## W11-002

The action 'calibrate_bench' was attempted with work_order_id 'w01-suite-W11-training-R14', but failed due to a missing processing prerequisite. The required output 'output:calibrate_bench' could not be produced, despite 'output:treat_core' being present in starting_stock. The immediate effect was: work_order_ended became true, candidate_voided was set to true, remaining_calls decreased by 1, and work_units decreased by 1. The failure indicates an unmet prerequisite not explicitly tied to input availability, possibly related to sequence constraints or hidden dependencies.

## W11-003

The action `form_core` was executed with work_order_id `w01-suite-W11-training-R11`, but it resulted in `candidate_void` due to a missing processing prerequisite. Pre-call inventory included `output:activate_joint`, `output:calibrate_bench`, `output:shape_joint`, and `output:tune_unit`, but the required output `output:form_core` was not produced. The operation consumed 1 work unit (from 21 to 20) and reduced remaining calls by 1 (from 29 to 28). The work_order_ended transitioned to `true`, and `candidate_voided` was set to `true`. The failure likely stems from an unmet prerequisite (e.g., unlisted input or state dependency), despite the tool `form_core` requiring no explicit inputs. The hypothesis: The `form_core` action failed because the workpiece lacked a hidden prerequisite (e.g., unprocessed state or missing indirect dependency), even though the tool's description specified no direct inputs.

## W11-004

The `package_unit` action failed in both cases due to missing prerequisites. In **R16**, `output:assemble_unit` was absent, while in **R17**, `output:tune_unit` was missing, despite `output:treat_core` being present in both. The tool likely requires **all three** outputs (`assemble_unit`, `tune_unit`, and `treat_core`) as prerequisites. When incomplete, the action triggers `candidate_void`, decrementing work units and calls, and scrapping the workpiece. The cross_feedback shows a successful `package_unit` call only when all prerequisites were met, confirming the necessity of all three inputs. No counterexamples contradict this rule, and unobserved cases (e.g., missing `treat_core`) remain uncertain. The required condition for `package_unit` is the presence of `assemble_unit`, `tune_unit`, and `treat_core` in available outputs.

## W11-005

The action `shape_joint` was attempted to produce `output:shape_joint`, but it failed with `candidate_void` due to a missing processing prerequisite. Before the call, available outputs included `output:assemble_unit`, `output:form_core`, and `output:treat_core`, but the required input for `shape_joint` (possibly `output:form_core` or another unlisted dependency) was not confirmed as present. The operation consumed 1 work unit and 1 remaining call, ending the work order with `candidate_voided: true`. The hypothesis is that the missing prerequisite was an unmet input requirement, despite `output:form_core` and `output:treat_core` being available.

## W11-006

The treat_core operation's failure was not due to output:treat_core being present in starting_stock, as counterexamples show it succeeded when absent. Instead, the candidate_void status likely resulted from missing prerequisites like output:form_core, which was removed in the observed case. However, counterexamples reveal treat_core completed without output:form_core in starting_stock or available_outputs, contradicting the hypothesis that it was required. The revised rule identifies that treat_core does not require output:form_core as an input, aligning with cases where it succeeded without it. The failure may instead stem from resource limits (work_units) or other unobserved prerequisites, as the evidence does not confirm output:form_core as a necessary input.

## W11-007

The action `tune_unit` was attempted but failed due to a **missing_processing_prerequisite**, resulting in `candidate_void` status and `work_order_ended`. Pre-call inventory included available outputs like `output:activate_joint` and `output:treat_core`, but the tuning station required unmet dependencies. This consumed 1 work unit and 1 call, leaving 18 work units and 26 remaining calls. The required output `output:tune_unit` was never produced, and submission via `finish_work_order` was not accepted. The failure was irreversible, scrapping the workpiece.

## W11-008

The action `activate_joint` produces `output:activate_joint` by consuming 1 work unit and 1 remaining call. It requires no prerequisites beyond the initial workpiece, as evidenced by cases where it succeeded even with existing outputs like `output:form_core` or `output:treat_core`. The immediate effect adds `output:activate_joint` to available_outputs, reduces `work_units` and `remaining_calls` by 1. All observed cases (R03, R06, R14, R15, R17, R18) confirm this outcome, with no failures due to missing inputs or repeated operations. The hypothesis: `activate_joint` succeeds if the operation has not been previously completed, regardless of other outputs, and consumes 1 work unit and 1 call per execution.

## W11-009

The action `assemble_unit` consistently produces `output:assemble_unit` when executed, consuming one work unit and reducing remaining calls by one. Prerequisites include the presence of starting_stock (e.g., `output:form_core`, `output:treat_core`, or other specified outputs) and sufficient work_units. Immediate effects add `output:assemble_unit` to available_outputs, decrementing work_units and remaining_calls. Success depends on prior inventory and tool-specific requirements, but no direct input dependencies are enforced by the tool itself. The hypothesis: `assemble_unit` succeeds if starting_stock includes required preconditions (e.g., `output:form_core` or `output:treat_core`) and work_units > 0, yielding `output:assemble_unit` and updating resource counts.

## W11-010

The action `calibrate_bench` was executed across multiple work orders, consistently producing the output `output:calibrate_bench` upon successful processing. Prerequisites included pre-existing outputs like `output:activate_joint` (in cases R07, R10, R11, etc.) or no prior processing (R06). The operation consumed 1 work unit and 1 remaining call, adding `output:calibrate_bench` to available outputs. Immediate effects included no failures (`processing_completed`) and resource deductions. Submissions via `finish_work_order` (e.g., R06) achieved `publication_accepted` when the required output `output:calibrate_bench` was present. Hypothesis: `calibrate_bench` succeeds if starting_stock includes necessary preconditions (e.g., `output:activate_joint`), yielding `output:calibrate_bench` and decrementing resources.

## W11-011

The action `form_core` consistently produces `output:form_core`, consumes 1 work unit and 1 call, and completes successfully (`processing_completed`) across all cases, including when `output:treat_core` is absent from starting_stock. The hypothesis that `form_core` requires `output:treat_core` as input is contradicted by a counterexample where `form_core` executed successfully without it. The tool’s description does not list `output:treat_core` as a prerequisite, and no other input is explicitly required. Thus, `form_core` requires no specific input beyond what is implicitly allowed by the system, and its only guaranteed output is `output:form_core` with resource deductions. Uncertainty remains about potential unobserved dependencies not reflected in the provided data.

## W11-012

{"action": "package_unit", "arguments": {"work_order_id": "w01-suite-W11-training-<case>"}, "immediate_effect": {"operation_status": "processing_completed", "added": ["output:package_unit"], "removed": [], "resource_changes": {"remaining_calls": -1, "work_units": -1}}, "hypothesis": "The 'package_unit' action succeeds when the packaging station is available, resources (1 work unit, 1 call) are sufficient, and no prerequisite outputs are missing. The presence of 'output:activate_joint' and other pre-processing outputs in starting_stock does not affect this step's success, as 'package_unit' requires only its own execution and resource allocation."}

## W11-013

The action `shape_joint` was executed with the prerequisite that `output:activate_joint` was available in the workpiece. This operation added `output:shape_joint` to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. The hypothesis is that when `output:activate_joint` is present, `shape_joint` will produce `output:shape_joint` with these resource costs. Evidence: All cases (R04-R18) confirmed `output:activate_joint` was available before the call, and the immediate effect consistently added `output:shape_joint` while decrementing work_units and remaining_calls.

## W11-014

The `treat_core` action successfully produces `output:treat_core` when no prior processing has been performed on the supplied stock (as in cases R01, R15, R19) or when only non-conflicting outputs (e.g., `output:activate_joint`, `output:shape_joint`) are present (cases R10, R13). It consumes 1 work unit and 1 remaining call, adding `output:treat_core` to available outputs. Prerequisites include absence of prior core-related processing (per `starting_stock`), but coexistence of other outputs (e.g., `output:activate_joint`) does not block success. Subsequent submissions (e.g., `finish_work_order`, `deliver`) depend on additional steps, not this action alone. Hypothesis: `treat_core` requires only unprocessed stock and sufficient resources, with no dependency on other outputs, and its success guarantees `output:treat_core` availability for downstream operations.

## W11-015

The action 'tune_unit' was executed with the prerequisite that 'output:activate_joint' was present in the starting_stock. This operation consumed 1 work unit and 1 remaining call, adding 'output:tune_unit' to available_outputs. Across all cases, the action succeeded (processing_completed), confirming that the tuning station requires only the activated joint output and sufficient resources to produce the tuning-station output. The hypothesis is that 'output:activate_joint' and available resources are necessary for 'tune_unit' to succeed, yielding 'output:tune_unit' and decrementing work_units/remaining_calls by 1.

## W11-016

The deliver action was executed successfully in three cases (R08, R09, R10), ending the work order with **publication_accepted** status. Prerequisites included the presence of the **activated joint** output (and optionally **treated core** or **formed core** in some cases) in the starting_stock. The immediate effect was **work_order_ended: true**, with no new outputs added, but all available_outputs were marked as missing post-delivery. Resource costs were negligible (no work units spent). The hypothesis: The deliver action succeeds when the workpiece meets the target (qualified product), which is confirmed by prior processing steps (e.g., activate_joint, treat_core, form_core) being completed, even if not explicitly required by the deliver tool itself.

## W11-017

The action 'finish_work_order' was executed with the work_order_id 'w01-suite-W11-training-R07', leveraging the presence of required outputs ('output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', 'output:tune_unit') and the submission tool 'finish_work_order'. This led to 'publication_accepted', ending the work order with 28 remaining calls and 21 work units. The hypothesis: the required outputs and correct submission tool usage confirmed the product-orion target, satisfying acceptance rules without resource depletion or missing prerequisites.

## W11-018

The action `deliver` was executed with the work_order_id `w01-suite-W11-training-R19`, but resulted in `publication_rejected`. Prerequisites included available outputs like `output:activate_joint` and `output:shape_joint` (per starting_stock), but other required processing (e.g., `assemble_unit`, `calibrate_bench`, `form_core`, `treat_core`, `tune_unit`) were not completed, as indicated by the `starting_stock` stating "All other listed processing has not been performed." The immediate effect was ending the work_order with `work_order_ended: true`, while `remaining_calls` decreased by 1 and `work_units` remained unchanged. The submission tool `deliver` was used, but the product failed acceptance due to incomplete required outputs (5/6 completed). Resource costs: 1 call used, no work_units spent. The hypothesis: `publication_rejected` likely stems from unmet acceptance rules requiring all outputs in the product’s acceptance rule, which were not fully completed before submission.

## W11-019

The action `finish_work_order` with target `product-orion` resulted in **publication_rejected** due to incomplete required outputs. Pre-call inventory included `output:treat_core` (from starting_stock) and other intermediate outputs (`activate_joint`, `assemble_unit`, etc.), but `product-orion` was never produced. The submission tool `finish_work_order` requires all outputs in the acceptance rule for `product-orion`, which were unmet. Immediate effect: `work_order_ended` became `true`, `remaining_calls` decreased by 1, and `available_outputs` were cleared. Resource costs: 5 work_units spent (from 24 to 19). Hypothesis: The rejection stems from missing `product-orion` in available_outputs, as its acceptance rule likely demands a finalized product not yet completed via prior processing steps.
