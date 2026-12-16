# L1 Skill Library

## R02-001

The 'expand_account' action's 'candidate_void' status does not reliably indicate irreversible failure, as counterexamples show processing completed ('processing_completed') with added outputs like 'account_expanded' and 'source_rows'. The status may coexist with successful processing, undermining claims of irreversible failure. Key uncertainty persists around prerequisites' necessity and the relationship between void status and output modifications. Pre-call conditions remain uncertain, with no consistent pattern across examples. The action's outcome depends on inventory changes and operation statuses, which vary independently of the void status. No definitive rule governs the status's implications, leaving outcomes open to variation.

## R02-002

expand_store with work_order_id ledger-r02-training-11 resulted in candidate_void status. The action removed account_index, base_worksheet, and dictionary_attached from available_outputs, consumed 1 work_unit and 1 remaining_call. Feedback indicated irreversible failure (process_score 0.0, reward 0) due to repeated operation on already processed outputs. The work_order_ended flag was set to true with 4 remaining work_units.

## R02-003

index_accounts requires dictionary_attached as a prerequisite. Its absence causes candidate_void status by preventing account_index production, despite tool's stated output. The operation consumes a work unit and ends the order when prerequisites are missing, contradicting the tool's claimed functionality. No other conditions are definitively supported by the evidence.

## R02-004

The action 'load_dictionary' voids the operation only if the dictionary is already attached, but this condition is inconsistently met across examples. The original case's 'candidate_void' status lacks confirmed pre-call state, while counterexamples show successful completion without prior 'dictionary_attached'. The revised rule: 'load_dictionary' requires 'dictionary_attached' as a prerequisite, but its absence does not guarantee completion. Uncertainty remains about the exact pre-call state in the original case and whether other unobserved conditions influence the outcome.

## R02-005

{"action": "map_lines", "arguments": {"work_order_id": "ledger-r02-training-15"}, "immediate_effect": {"operation_status": "candidate_void", "output_changes": {"removed": ["mapped_rows"], "replaced": {"account_index": "account_index"}, "remaining_calls": 5, "work_units": 5}}}

## R02-006

The action 'expand_account' adds 'account_expanded' and 'source_rows' to available_outputs when executed with a valid 'base_worksheet' and sufficient work_units, consuming 1 call and 1 work unit. However, this outcome is contingent on the absence of conflicting prerequisites. The counterexample shows failure ('candidate_void') when these outputs are not present post-action, indicating the operation's success depends on initial state compatibility. Pre-call conditions must verify 'base_worksheet' availability and absence of conflicting outputs like 'account_expanded' or 'source_rows' to ensure deterministic processing_completion. Work_units and remaining_calls must also meet thresholds to avoid premature exhaustion. Uncertainty remains about secondary dependencies not observed in examples.

## R02-007

The action 'index_accounts' produces 'account_index' but its success depends on prerequisite availability. The operation may complete as 'processing_completed' if 'dictionary_attached' and 'base_worksheet' are present, but fails as 'candidate_void' if prerequisites are missing. The status is uncertain without full input verification. One counterexample shows failure when required outputs are absent, contradicting initial assumptions of guaranteed success. The revised rule acknowledges both outcomes based on input conditions, preserving uncertainty about direct dependencies. The exact status names are 'processing_completed' (success) and 'candidate_void' (failure).

## R02-008

load_dictionary was executed when 'dictionary_attached' was missing from starting_stock, achieving processing_completed by adding it to available_outputs. This enables subsequent steps like map_lines. However, if 'dictionary_attached' was already present (as in the counterexample), the tool's redundant application voided the candidate. Hypothesis: 'load_dictionary' is necessary only when 'dictionary_attached' is absent. Testable condition: check if 'dictionary_attached' is missing pre-call. Status names: processing_completed (if prerequisite met) or candidate_void (if prerequisite already satisfied). Uncertainty remains about indirect dependencies not observed in examples.

## R02-009

The action **expand_period** was applied with the argument **work_order_id** set to the opening value. This resulted in the **processing_completed** status, adding the output **period_expanded** to available_outputs. The call count and work_units both decreased by 1, reflecting the single-use processing cost. The prerequisite **base_worksheet** was confirmed present, ensuring the operation's validity. No failures or voids occurred, and the output **period_expanded** is now available for subsequent steps like aggregation or publication.

## R02-010

The action 'expand_store' requires 'base_worksheet' and 'dictionary_attached' in starting_stock to succeed. The counterexample shows that without 'dictionary_attached', the operation fails with 'candidate_void' despite 'base_worksheet' being present. The initial claim of success without prerequisites was incorrect. The revised rule states that 'expand_store' needs both 'base_worksheet' and 'dictionary_attached' to be present in starting_stock to avoid candidate_void. This aligns with the consistent cases where 'dictionary_attached' was available, and the counterexample where it was missing. Uncertainty remains about other potential prerequisites not observed in the examples.

## R02-011

map_lines was executed with work_order_id: ledger-r02-training-05, consuming 1 work unit. Pre-call inventory confirmed 'source_rows' was present, post-call 'mapped_rows' was created. The operation_status is processing_completed with process_score 0.75, but two counterexamples show candidate_void outcomes when 'source_rows' was present. This indicates 'source_rows' is a necessary but not sufficient prerequisite. The exact status names are processing_completed (successful) and candidate_void (failed). Uncertainty remains about additional factors causing failures, as no hidden causes or exceptions are assumed. The testable pre-call condition is 'source_rows' must be present in available_outputs before map_lines execution.
