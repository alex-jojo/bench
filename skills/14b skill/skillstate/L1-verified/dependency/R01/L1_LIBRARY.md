# L1 Skill Library

## R01-001

The action `expand_account` with work_order_id `ledger-r01-training-13` resulted in `candidate_void` due to missing prerequisites. Pre-call inventory included `account_index`, `base_worksheet`, and `period_expanded`, but `account_expanded` was absent. The operation consumed 1 work unit and 1 call, ending the work order. Hypothesis: The failure arose from incomplete dependencies (e.g., missing `account_expanded` or unmet tool prerequisites) despite available outputs. Immediate effect: `candidate_voided` set to true, `work_order_ended` true, and `available_outputs` unchanged.

## R01-002

The action `expand_store` was attempted with work_order_id `ledger-r01-training-11`, but it failed due to a missing prerequisite. The required output `store_expanded` was not available in the pre-call inventory (`available_outputs` included `account_index`, `base_worksheet`, and `dictionary_attached`, but not `store_expanded`). This caused the operation to be marked as `candidate_void`, consuming one work unit and reducing remaining calls by one. The work order ended immediately. The submission tool `publish` was not triggered because the deliverable `store_expanded` was unmet. **Hypothesis**: The absence of `store_expanded` in the initial state (due to uncompleted dependencies like `map_lines` or `expand_store` itself) caused the operation to fail, as the tool requires the store group to be exposed but no prior processing achieved this.

## R01-003

The action `index_accounts` failed due to a missing prerequisite, specifically the absence of `source_rows` in available outputs, not `dictionary_attached` as initially hypothesized. Counterexamples confirm that `index_accounts` succeeds when `source_rows` is present, regardless of `dictionary_attached`, which is not a stated prerequisite. The tool's description does not list `dictionary_attached` as required, and cases where `source_rows` was absent resulted in failure, while its presence enabled completion. Thus, `source_rows` is the necessary and sufficient condition for `index_accounts`, and its absence voided the candidate. Other factors like `dictionary_attached` are irrelevant to this operation's success.

## R01-004

The action `load_dictionary` with argument `work_order_id`: `ledger-r01-training-12` was attempted but resulted in `candidate_void` because the operation was already performed (repeated application). The pre-call inventory included `available_outputs`: `account_expanded`, `base_worksheet`, `period_expanded`, `source_rows`, `store_expanded`, but `dictionary_attached` was absent. The operation's irreversible failure status was `true`, ending the work order and reducing `work_units` by 1 and `remaining_calls` by 1. The required output `dictionary_attached` was not added, and the `candidate_voided` flag was set to `true`, indicating the operation was voided due to duplication. The hypothesis: Reapplying `load_dictionary` after its prior completion caused the void, as processing is single-use and repeated operations are invalid.

## R01-005

The `map_lines` action's success depends on the presence of `source_rows` and other prerequisites. In **R15**, `source_rows` was absent, causing `candidate_void`, aligning with the skill's claim. However, **R16**'s failure despite `source_rows` being present contradicts this, as cross_feedback shows `map_lines` succeeded when `source_rows` was available (e.g., added `mapped_rows` and removed `source_rows`). This suggests the skill's assertion about R16 may be incorrect, as the counterexamples demonstrate that `source_rows` alone is not sufficient—other prerequisites (e.g., `account_index`, `dictionary_attached`) might be missing. The revised rule clarifies that `source_rows` is necessary but not always sufficient, and failures in R16 may stem from unrecorded prerequisites or redundant processing. Uncertainty remains about whether additional inputs are required beyond `source_rows` for `map_lines` to succeed.

## R01-006

The action `expand_account` with argument `work_order_id` successfully produced `account_expanded` and `source_rows` in all cases, consuming 1 remaining_call and 1 work_unit. Prerequisites included the presence of `base_worksheet` in starting_stock and unprocessed account groups. The immediate effect added required outputs for downstream operations like `publish`, with no failures observed. Resource costs were consistent across cases, and the operation status was `processing_completed` in all instances.

## R01-007

```json
{
  "skill": "The action `index_accounts` with argument `work_order_id` from `opening.initial.work_order_id` successfully produces `account_index` when the base worksheet is available, regardless of other expanded groups. Immediate effect: adds `account_index` to available outputs, reduces `remaining_calls` by 1 and `work_units` by 1. The operation succeeds if the work_order_id is valid and the base worksheet exists, even if other prerequisites like `source_rows` or expanded groups are missing. This is supported by cases R06, R09, R11, and R16, where `index_accounts` completed despite varying initial missing outputs, confirming that only the base worksheet and valid work_order_id are critical prerequisites for this action's success."
}
```

## R01-008

The action `load_dictionary` with argument `work_order_id` (e.g., `ledger-r01-training-04`) was performed. **Immediate effect**: `processing_completed` added output `dictionary_attached` to `available_outputs`, consumed 1 work unit and 1 remaining call. **Prerequisites**: Required `work_order_id` from `opening.initial.work_order_id`. **Resource costs**: `work_units` decreased by 1, `remaining_calls` decreased by 1. **Observations**: All cases confirmed `dictionary_attached` was added successfully, though later publication outcomes (e.g., `publication_rejected` in R20) depended on subsequent steps. **Hypothesis**: `load_dictionary` succeeds if `work_order_id` is valid and `available_outputs` lacks `dictionary_attached`, but fails if prerequisites (e.g., missing `work_order_id`) or resources (e.g., `work_units` exhausted) are unmet. **Evidence**: 9 cases confirmed `dictionary_attached` addition with `processing_completed`, no direct failures from this action alone.

## R01-009

The action `expand_period` was executed with the argument `work_order_id` bound to the respective ledger ID. It required the base worksheet and any initially available outputs like `account_index` or `dictionary_attached` depending on the case. The immediate effect was adding `period_expanded` to available outputs, decrementing `remaining_calls` and `work_units` by 1. No outputs were removed. The operation status was `processing_completed` in all cases, confirming successful expansion of the period key. The hypothesis: When `expand_period` is applied with the base worksheet and sufficient resources, it produces `period_expanded` and consumes one call and work unit, regardless of later submission outcomes.

## R01-010

The action `expand_store` was executed with argument bindings `{"work_order_id": "ledger-r01-training-XX"}`. **Immediate effect**: `store_expanded` was added to `available_outputs` (previously containing `base_worksheet`, `account_index`, or `period_expanded` depending on the case), while `remaining_calls` and `work_units` each decreased by 1. **Prerequisites**: The worksheet must have had `base_worksheet` and at least one of `account_index` or `period_expanded` (as seen in cases R02, R12, etc.). **Resource costs**: 1 call and 1 work unit consumed. **Hypothesis**: When `expand_store` is applied to a worksheet with `base_worksheet` and either `account_index` or `period_expanded` present, it successfully generates `store_expanded`, reducing remaining calls and work units by 1. This aligns with observed outcomes where `store_expanded` was added without failure, assuming the required inputs were present in the pre-call inventory.

## R01-011

The action 'map_lines' was executed with the argument binding {'work_order_id': 'ledger-r01-training-...'}, replacing 'source_rows' with 'mapped_rows' in available outputs (removed: ['source_rows'], added: ['mapped_rows']). Resource costs: remaining_calls decreased by 1, work_units decreased by 1. Immediate effect: processing_completed. Prerequisites: 'source_rows' must be present in available_outputs (confirmed in all cases). Publication outcomes vary by required_output: accepted when 'mapped_rows' matched the target (R05, R06, R10), but rejected in R20 due to mismatched required_output ('source_rows' vs. 'store_totals'). Hypothesis: 'map_lines' succeeds when 'source_rows' exists, producing 'mapped_rows' and consuming 1 work unit/call; publication acceptance depends on 'mapped_rows' aligning with the work_order's required_output.
