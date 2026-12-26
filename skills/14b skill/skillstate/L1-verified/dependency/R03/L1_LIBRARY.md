# L1 Skill Library

## R03-001

The action `expand_account` fails with **candidate_void** when reapplied after completion, voiding the candidate and ending the work order. This occurs if `account_expanded` is already present, consuming a work unit without adding new outputs. However, counterexamples show that reapplying `expand_account` sometimes adds `account_expanded` without ending the order, contradicting the rule. The failure depends on whether the operation was previously applied and whether `account_expanded` exists, but uncertainty remains about when reusing completed operations definitively voids the candidate. The rule is partially supported but requires clarification on conditions for voiding versus successful reuse.

## R03-002

The action `expand_period` with work_order_id `ledger-r03-training-13` failed due to a **candidate_void** status, indicating either a repeated operation or missing prerequisites. Before the call, the available outputs were `base_worksheet`, `dictionary_attached`, and `store_expanded` (from prior `expand_store`). The operation consumed 1 work unit and 1 remaining call, ending the work_order. No new outputs were added; `period_expanded` (the required_output) remained unproduced. The failure likely stemmed from attempting to expand a period group without fulfilling dependencies (e.g., unindexed accounts or unmapped rows), or reapplying a voided operation. The deliverable `period_expanded` was not achieved, and the task terminated prematurely.

## R03-003

The action `index_accounts` was attempted with work_order_id `ledger-r03-training-12`, but it failed with status **candidate_void** due to missing prerequisites. The required input `source_rows` (needed for indexing) was absent from the initial `starting_stock` of `base_worksheet` and `store_expanded`, and the prerequisite `dictionary_attached` was never established. This voided the candidate, ending the work order and reducing remaining_calls by 1 and work_units by 1. The output `account_index` was never produced, and `candidate_voided` was set to true. **Hypothesis**: The failure stemmed from missing `source_rows` and unattached dictionary, which are indirect dependencies for `index_accounts`. The deliverable `account_index` remains unmet, and the order is scrapped.

## R03-004

The `load_dictionary` operation voided the candidate when `dictionary_attached` was already present, indicating redundancy. This aligns with three counterexamples where the same condition caused voiding, confirming the prerequisite: `dictionary_attached` must be absent before applying `load_dictionary`. The operation’s failure was not due to missing inputs but to duplicate execution. Publication remained unaccepted as `source_rows` were unmet. Uncertainty persists if other prerequisites (e.g., unindexed accounts) could also cause voiding, but the evidence strongly ties voiding to redundant `dictionary_attached`.

## R03-005

The action 'map_lines' requires both 'source_rows' and 'account_index' to be present in available_outputs, as their absence caused voiding in two cases. However, counterexamples show that their presence does not guarantee success, as 'map_lines' sometimes voided even with these prerequisites met. This suggests additional unobserved conditions, such as resource limits or work order constraints, may influence outcomes. The exact relationship between prerequisites and success remains uncertain due to conflicting results when required inputs are present but voiding still occurs.

## R03-006

The action `expand_account` with argument `work_order_id` was applied across multiple cases, consistently producing `account_expanded` as an added output. Immediate effects included decrementing `remaining_calls` and `work_units` by 1, and processing was marked as completed. The prerequisite inventory for each case included `base_worksheet` and optionally `dictionary_attached` or `store_expanded`, but no missing inputs were recorded for this operation. The hypothesis is that `expand_account` succeeded due to available starting_stock and unexpired resources, though later publication outcomes varied based on additional required outputs like `period_expanded` or `source_rows`. Resource costs were minimal (1 call, 1 work unit), and no pre-call inventory conflicts were observed.

## R03-007

The action `index_accounts` reliably generates `account_index` while consuming one work unit and call. Prerequisites include `base_worksheet`, but `dictionary_attached` remains uncertain—some cases succeed without it, while others fail when absent. Required output `account_index` is consistently added upon success. No definitive evidence confirms `dictionary_attached` as mandatory, though its absence correlates with failures in specific scenarios. Resource limits and repeated processing do not override this uncertainty. The required_output `account_index` is distinct from inputs like `dictionary_attached`, which may be indirectly available or optional. Cases with `dictionary_attached` present show no additional constraints, but its absence does not universally prevent success. Uncertainty persists about whether `dictionary_attached` is a direct prerequisite or merely a contextual factor. Publication acceptance depends solely on `account_index` being present, independent of `dictionary_attached`'s status.

## R03-008

The action `load_dictionary` was executed with the argument `work_order_id` set to the respective work order (e.g., `ledger-r03-training-06`). In all cases, the operation succeeded (`processing_completed`), adding the output `dictionary_attached` to the worksheet. Resource costs included decrementing `remaining_calls` by 1 and `work_units` by 1. The prerequisite for this action was the presence of the `work_order_id` and the base worksheet (`base_worksheet`), which were confirmed in the pre-call inventory. The hypothesis is that `load_dictionary` succeeds when the work order ID is valid and the base worksheet exists, as evidenced by the consistent addition of `dictionary_attached` and the absence of failures in all cases.

## R03-009

The action `expand_period` was applied with the argument `work_order_id` from the initial work order. It required the absence of `period_expanded` and `source_rows` in the pre-call inventory, which were confirmed missing in all cases. The operation completed successfully, adding `period_expanded` and `source_rows` to the available outputs while consuming one call and one work unit. The hypothesis is that `expand_period` succeeds when `period_expanded` and `source_rows` are not already present, and the worksheet contains the base worksheet with exposed period groups. Immediate effect: outputs `period_expanded` and `source_rows` added; no outputs removed. Status: `processing_completed`.

## R03-010

The action 'expand_store' with argument bindings {'work_order_id': 'opening.initial.work_order_id'} was applied when the worksheet had 'base_worksheet' in available_outputs and 'store_expanded' was missing from initially_missing_outputs. The immediate effect added 'store_expanded' to available_outputs, reduced remaining_calls and work_units by 1, and achieved processing_completed status. This succeeded across all cases where 'store_expanded' was required but not yet present, confirming that the action is valid when the store group is exposed and the prerequisite outputs are in starting_stock or available_outputs. The hypothesis is that 'expand_store' will succeed if the worksheet contains the base worksheet and the store group is exposed, with no prior completion of 'store_expanded'.

## R03-011

The action `map_lines` with argument `work_order_id` (bound to `opening.initial.work_order_id`) successfully replaced `source_rows` with `mapped_rows` in available_outputs, consuming 1 work unit and 1 remaining call. This required `source_rows` to be present and `mapped_rows` absent pre-action, which was confirmed in all 5 cases. The operation status was `processing_completed` in every instance, with no resource depletion failures. The hypothesis: `source_rows` presence and `mapped_rows` absence predict `map_lines` success, yielding `mapped_rows` and reducing resources by 1 each.
