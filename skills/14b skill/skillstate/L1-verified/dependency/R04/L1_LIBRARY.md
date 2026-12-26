# L1 Skill Library

## R04-001

The action `expand_account` with argument `work_order_id: ledger-r04-training-11` failed due to a missing prerequisite: the required output `account_expanded` was not available in the initial `available_outputs` (which included only `account_index`, `base_worksheet`, and `dictionary_attached`). This caused the operation status to become `candidate_void`, ending the work order. Resource costs included a decrement of 1 work unit and 1 remaining call. The deliverable `account_expanded` was never produced, and publication was rejected as the worksheet did not meet the required output. The failure was irreversible, and no outputs were added or removed beyond state changes (`candidate_voided` and `work_order_ended` set to true).

## R04-002

The action `expand_period` was attempted with work_order_id `ledger-r04-training-13`, but it failed due to a missing prerequisite. The required output `period_expanded` was not available in the initial state (`available_outputs` included `account_index`, `base_worksheet`, and `store_expanded`), and the operation status became `candidate_void`. This voided the candidate, reduced `remaining_calls` by 1 (from 6 to 5), and `work_units` by 1 (from 6 to 5). The `work_order_ended` flag was set to true. The hypothesis is that the absence of `period_expanded` in the initial inventory caused the operation to fail, as the tool requires this output to proceed. No outputs were added or removed due to the failed operation.

## R04-003

The action `index_accounts` failed because the prerequisite `account_index` was missing, not due to a prior operation conflict. Counterexamples show that when `account_index` was unavailable, the operation voided the candidate, contradicting claims of prior conflicts. The required_output `source_rows` was unmet, but the root cause was the absence of `account_index`, not supplier duplication. Publication rejection stemmed from missing prerequisites, not repeated processing. Uncertainty remains about whether `account_index` is strictly required or if other factors could also void the candidate.

## R04-004

The action `load_dictionary` was executed with the argument `work_order_id` set to `ledger-r04-training-12`. The immediate effect was `candidate_void`, as the operation failed due to missing prerequisites (e.g., `dictionary_attached` was not present in `available_outputs` before the call). The state changes included decrementing `remaining_calls` by 1 and `work_units` by 1, while marking `candidate_voided` and `work_order_ended` as true. The hypothesis is that the failure occurred because the required output `dictionary_attached` was not yet available, and the operation could not be completed without it. This aligns with the evidence showing `dictionary_attached` was in `initially_missing_outputs` and not present in `available_outputs` prior to the call.

## R04-005

The 'map_lines' action requires 'source_rows' as a prerequisite. When 'source_rows' was present, 'map_lines' succeeded, producing 'mapped_rows' and consuming 'source_rows'. Failures occurred when 'source_rows' was absent, leading to 'candidate_void'. Counterexamples confirm that 'source_rows' availability determines success, not 'mapped_rows' presence. The original hypothesis correctly identified missing inputs as the cause but conflated input and output roles. The necessary condition is 'source_rows' in available outputs before invoking 'map_lines'.

## R04-006

The action `expand_account` with argument `work_order_id` was applied when `account_expanded` was missing from the initial `available_outputs` (confirmed in all 7 cases). The immediate effect was adding `account_expanded` to outputs, reducing `remaining_calls` by 1 and `work_units` by 1. This succeeded because the prerequisite `base_worksheet` (present in all cases) and other starting_stock items (e.g., `account_index`, `dictionary_attached`) were available. The hypothesis: `expand_account` completes when `base_worksheet` is present and `account_expanded` is missing, producing `account_expanded` and consuming 1 call/unit. Publication outcomes (accepted/rejected) depend on later steps, not this action's direct effect.

## R04-007

The action `index_accounts` requires `account_index` to be absent from `available_outputs` and `base_worksheet` to be present (always in starting_stock). Four successful cases confirmed this, while a counterexample showed `candidate_void` when `account_index` was already present, invalidating the hypothesis that its absence was optional. The operation adds `account_index` to outputs and consumes one work unit. Publication depends on `account_index` being present, as seen in R06/R09. Uncertainty remains about whether other prerequisites (e.g., specific worksheet expansions) might interact, but the evidence directly links execution to `account_index`'s absence and `base_worksheet`'s presence.

## R04-008

The action `load_dictionary` was executed with the argument `work_order_id` from the opening initial state. Prerequisites included the presence of `base_worksheet` in starting_stock and no prior `dictionary_attached` in available_outputs. Immediate effect: `dictionary_attached` was added to available_outputs, with `remaining_calls` and `work_units` each reduced by 1. Operation status was `processing_completed` in all cases. Resource costs: 1 call and 1 work unit consumed. Hypothesis: When `load_dictionary` is applied to a work_order with `base_worksheet` present and no existing `dictionary_attached`, it successfully attaches the dictionary, consuming 1 call and 1 work unit, regardless of other starting_stock contents.

## R04-009

The action `expand_period` with argument `work_order_id` successfully added `period_expanded` and `source_rows` to available outputs, consuming 1 remaining call and 1 work unit. Immediate effects included resource depletion and output addition. However, publication acceptance depended on meeting the `required_output` (e.g., `dictionary_attached` in R19 was missing, causing rejection). Hypothesis: `expand_period` succeeds if `period_expanded` and `source_rows` are added, but publication requires all `required_output` dependencies (e.g., `dictionary_attached`, `mapped_rows`, or `store_totals`) to be present, which may not be guaranteed by this action alone.

## R04-010

The action `expand_store` with argument `work_order_id` successfully produces `store_expanded` when applied to a worksheet containing `base_worksheet` in starting_stock. It consumes one call and one work unit, adding `store_expanded` to available outputs. Immediate effect: processing completes, `store_expanded` is added, and resources decrement by 1. Hypothesis: `expand_store` succeeds if `base_worksheet` is present, and no prior operations conflict, ensuring `store_expanded` is available for subsequent deliverables like `period_expanded` or `source_rows`.

## R04-011

The action 'map_lines' was executed with the argument work_order_id, transforming 'source_rows' into 'mapped_rows' by removing the former and adding the latter to available_outputs. This consumed one work unit and one remaining call, reflecting a processing_completed status. The hypothesis is that the presence of 'source_rows' in available_outputs and the correct tool order (including 'map_lines' prior to 'publish') enabled the operation's success, as evidenced by the consistent removal of 'source_rows' and addition of 'mapped_rows' across cases R05, R06, R07, R10, and R20, despite varying required_outputs and initial missing outputs.
