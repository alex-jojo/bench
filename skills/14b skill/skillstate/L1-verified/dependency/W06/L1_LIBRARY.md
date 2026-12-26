# L1 Skill Library

## W06-001

The `assemble_unit` action failed due to a missing processing prerequisite, as the required inputs for assembly were not present in the available outputs. In both cases, the work order ended with `candidate_void` status, and work units were consumed (R13: -1, R14: -2). Available outputs before the action included `output:activate_joint` and `output:treat_core` (R14) or `output:shape_joint` (R13), but critical components like `output:form_core` or `output:calibrate_bench` were absent, preventing successful assembly. The failure aligns with the `missing_processing_prerequisite` terminal cause, indicating incomplete prior processing steps.

## W06-002

The action `calibrate_bench` failed with status `candidate_void` due to a `missing_processing_prerequisite`, despite no explicit input requirements. Pre-call inventory included outputs from unrelated operations (`output:activate_joint`, `output:form_core`, `output:treat_core`), but the tool's execution required unmet conditions. The workpiece was scrapped, work_units decreased by 1, and `work_order_ended` was set to true. Hypothesis: The prerequisite likely involved an unlisted dependency (e.g., uncalibrated fixture state or missing contextual setup), though the tool's documentation does not specify inputs. The failure highlights a gap between documented requirements and actual execution conditions.

## W06-003

The action `form_core` requires the prerequisite `output:treat_core` to succeed, as evidenced by counterexamples where it completed successfully when this output was present. The initial failure in `w01-suite-W06-training-R11` occurred because `output:treat_core` was missing from available outputs, despite `output:calibrate_bench` and `output:shape_joint` being present. This indicates that `output:treat_core` is necessary for `form_core`, while other outputs like `output:calibrate_bench` are not strictly required. The revised rule clarifies that `output:treat_core` must be available before invoking `form_core`, resolving the earlier claim of missing prerequisites. Uncertainty remains about whether additional prerequisites might exist in unobserved cases.

## W06-004

The failure of `package_unit` in `w01-suite-W06-training-R18` likely resulted from an unverified missing prerequisite, as tool definitions do not explicitly specify required inputs for `package_unit`. While available outputs included `output:treat_core` and others, the absence of an unspecified input (e.g., `output:assemble_unit` or `output:tune_unit`) may have caused `candidate_void`. Cross-feedback examples show `package_unit` succeeded when unspecified prerequisites were presumably met, but without explicit input requirements, the exact missing prerequisite remains uncertain. The work order ended due to this failure, with work units and calls reduced. Uncertainty persists about direct dependencies, as tool definitions lack clarity on required inputs for packaging.

## W06-005

The action `shape_joint` failed due to a missing prerequisite, despite available outputs `output:form_core` and `output:treat_core`. Counterexamples show `shape_joint` succeeded when `output:assemble_unit` or `output:calibrate_bench` were also present, suggesting these are implicit prerequisites. The absence of these outputs in the original case, combined with the `candidate_void` status, confirms the failure stemmed from incomplete prior processing. The tool definition for `shape_joint` does not explicitly list prerequisites, but the evidence indicates `assemble_unit` or `calibrate_bench` are required alongside `form_core` and `treat_core`. Uncertainty remains about whether both or either is sufficient, as the data does not clarify this dependency.

## W06-006

The 'tune_unit' action requires both 'output:calibrate_bench' and 'output:assemble_unit' as prerequisites, as evidenced by failures in R16 (missing 'assemble_unit') and R17 (missing 'calibrate_bench') despite other outputs being present. Cross-feedback confirms this: when both prerequisites were available, 'tune_unit' succeeded (counterexamples). The rule is consistent with all observed outcomes, as failures occurred only when either prerequisite was absent. The required outputs are distinct from inputs and products, and the failure mechanism aligns with missing dependencies, not resource limits or repeated processing. The hypothesis remains uncontradicted by the provided data.

## W06-007

The action `activate_joint` successfully produced `output:activate_joint` in all cases (R03, R15, R17, R18, R19) when executed with the required work_units (24 → 23) and remaining_calls (32 → 30). Prerequisites included no prior processing (R03) or existing `output:form_core`/`output:treat_core` (R17–R19), but these did not block activation. Immediate effects added `output:activate_joint` to `available_outputs` and consumed 1 work unit and 1 call. Submission via `finish_work_order` in R03 succeeded after activation, confirming `output:activate_joint` met the target. No failures or missing inputs were recorded, though `starting_stock` varied across cases.

## W06-008

The action 'assemble_unit' was executed across multiple work orders (e.g., R05-R20), producing 'output:assemble_unit' and consuming 1 work unit and 1 remaining call per execution. All cases confirmed processing_completion, with 'output:assemble_unit' added to available_outputs. Prerequisites included starting_stock with 'output:activate_joint' or 'output:treat_core' (depending on the case), but no explicit input dependencies were required for 'assemble_unit' itself. Submissions via 'finish_work_order' or 'deliver' later accepted the product when all required outputs were present. Hypothesis: 'assemble_unit' succeeds when the workpiece is in a valid state (as per starting_stock and available_outputs), and its output is necessary for downstream delivery or product acceptance.

## W06-009

The action 'calibrate_bench' was executed across multiple work orders (R06-R20), consistently producing 'output:calibrate_bench' and consuming 1 work unit and 1 remaining call. Prerequisites included pre-existing outputs like 'output:activate_joint' or 'output:shape_joint' in starting_stock. Immediate effects added 'output:calibrate_bench' to available_outputs, reduced work_units by 1, and decremented remaining_calls by 1. All cases reported 'processing_completed' status, with no failures or resource exhaustion. The hypothesis: calibrating the bench requires no direct inputs beyond initial stock, but consumes fixed resources (1 work unit, 1 call) and generates the calibrated fixture output, which is critical for downstream assembly or delivery targets.

## W06-010

The action `form_core` was executed with the prerequisite of `output:treat_core` in the available_outputs. This added `output:form_core` to the available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. The operation status was `processing_completed` in all cases, confirming successful execution. The hypothesis is that `form_core` requires `output:treat_core` as input and produces `output:form_core`, with resource costs of -1 work unit and -1 remaining call. No failures were recorded, and submissions (e.g., `finish_work_order`) occurred later, separate from this processing step.

## W06-011

The action `package_unit` was executed successfully in all cases, adding `output:package_unit` to available_outputs. Each execution consumed 1 work unit and 1 remaining call. The operation succeeded despite varying starting_stock configurations (e.g., presence of `output:treat_core`, `output:form_core`, or `output:activate_joint`), suggesting no explicit prerequisites beyond the workpiece's initial state. Resource costs were consistent: work_units decreased by 1, and remaining_calls decreased by 1 per call. The operation status was `processing_completed` in all instances, with no failures or irreversible issues recorded. The added output `output:package_unit` became part of the available inventory, enabling further steps toward the `delivered` target via the `deliver` tool.

## W06-012

The action 'shape_joint' was executed, requiring 'output:activate_joint' as a prerequisite. It successfully produced 'output:shape_joint', adding it to available_outputs. This consumed 1 work unit and 1 remaining call, with operation status 'processing_completed'. The hypothesis is that when 'output:activate_joint' is present, 'shape_joint' adds 'output:shape_joint' while decrementing resources, aligning with all observed cases where this action succeeded under identical prerequisites.

## W06-013

The `treat_core` action produces `output:treat_core` by consuming 1 work unit and 1 remaining call. It requires no prior outputs but assumes the workpiece is in a state where core-treatment is permissible (e.g., no prior `treat_core` execution). Immediate effect: `output:treat_core` is added to available_outputs. Resource costs: work_units decreases by 1, remaining_calls decreases by 1. Hypothesis: If the workpiece has not yet completed `treat_core` and has ≥1 work unit and ≥1 remaining call, executing `treat_core` will succeed, adding `output:treat_core` and reducing resources by 1 each. Cases with conflicting prerequisites (e.g., missing `output:activate_joint`) do not invalidate this, as `treat_core` operates independently of other processing steps.

## W06-014

{"action":"tune_unit","arguments":{"work_order_id":"w01-suite-W06-training-R07"},"prerequisites":{"available_outputs":["output:activate_joint","output:assemble_unit","output:calibrate_bench","output:form_core","output:shape_joint","output:treat_core"],"work_units":21,"remaining_calls":29},"immediate_effect":{"operation_status":"processing_completed","added":["output:tune_unit"],"removed":[],"resource_costs":{"remaining_calls":-1,"work_units":-1}},"submission_outcomes":[{"target":"output:tune_unit","tool":"finish_work_order","status":"publication_accepted"},{"target":"delivered","tool":"deliver","status":"unknown"}]},"hypothesis":"The 'tune_unit' action succeeds when required starting_stock (activated joint, formed core, treated core) and sufficient work_units (≥1) are present. Submission via 'finish_work_order' accepts the output if all required processing is complete, while 'deliver' outcomes depend on unobserved product acceptance rules."}

## W06-015

The action 'deliver' was executed with the required_output 'delivered' using the submission tool 'deliver'. Immediate effect: operation_status 'publication_accepted', work_order_ended set to true, remaining_calls decreased by 1. Pre-call inventory included all available_outputs (output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:package_unit, output:shape_joint, output:treat_core, output:tune_unit), which were marked as missing post-delivery. Resource costs: no work_units spent. Hypothesis: The presence of required outputs (activated joint, treated core) and correct submission tool usage predicted 'publication_accepted' status, ending the work order with no inventory depletion.

## W06-016

```json
{
  "action": "finish_work_order",
  "prerequisites": {
    "available_outputs": ["output:activate_joint", "output:calibrate_bench", "output:shape_joint"],
    "submission_tool": "finish_work_order"
  },
  "immediate_effect": {
    "operation_status": "publication_accepted",
    "state_changes": {
      "work_order_ended": true,
      "remaining_calls": -1,
      "available_outputs": "missing_after"
    }
  },
  "hypothesis": "The submission succeeded because required outputs were present and the correct tool was used, fulfilling the product-vela target."
}
```

## W06-017

The hypothesis that submission failed due to missing assemble_unit and treat_core is contradicted by counterexamples where deliver succeeded with those outputs present. The required outputs for product delivery remain uncertain, as the available evidence does not clarify which specific outputs are mandatory beyond the presence of shaped joint and activated joint. The publication_rejected case may involve other unobserved prerequisites or inventory states not captured in the provided examples.

## W06-018

The action `finish_work_order` was called with required_output `product-vela`, but it failed with `publication_rejected` due to incomplete processing. Prerequisites included available outputs like `output:treat_core` (from starting_stock) and others, but missing required outputs (e.g., `product-vela` not fully assembled). Immediate effect: work_order_ended became true, remaining_calls decreased by 1, and `available_outputs` were cleared. The hypothesis is that insufficient processing steps (only 2/3 required outputs completed) caused rejection, despite correct submission tool usage.
