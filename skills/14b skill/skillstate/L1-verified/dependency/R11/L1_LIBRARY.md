# L1 Skill Library

## R11-001

```json
{
  "action": "expand_period",
  "arguments": {"work_order_id": "ledger-r11-training-13"},
  "immediate_effect": {
    "operation_status": "candidate_void",
    "outputs_changed": {
      "added": [],
      "removed": [],
      "replaced": ["candidate_voided", "work_order_ended"]
    },
    "resource_costs": {
      "remaining_calls": -1,
      "work_units": -1
    }
  },
  "prerequisites": {
    "available_before": ["account_expanded", "base_worksheet", "dictionary_attached"],
    "missing": ["source_rows", "period_expanded"]
  },
  "hypothesis": "The 'expand_period' operation failed (candidate_void) due to missing prerequisites: 'source_rows' and 'period_expanded' were not present in the available_outputs before execution, which are required for period expansion. The operation consumed a call and work unit but did not produce the required_output 'period_expanded' or any new outputs, leading to work_order_ended." 
}
```

## R11-002

The action 'expand_store' failed due to a prerequisite violation (candidate_void), but counterexamples show the failure may not always stem from missing 'store_expanded'. Some cases added 'store_expanded' yet failed, indicating other prerequisites (e.g., 'period_expanded', 'account_index') might be unmet. The hypothesis that 'store_expanded' absence caused the failure is contradicted by instances where it was present but other outputs were missing. Required_output status depends on the specific missing prerequisite, which remains uncertain without further evidence. The revised rule: 'expand_store' fails if any unmet prerequisite exists, but the exact missing input cannot be determined from the data.

## R11-003

The action `index_accounts` was attempted with work_order_id `ledger-r11-training-12`, but failed with status `candidate_void` due to missing prerequisites. Pre-call inventory included `account_expanded`, `base_worksheet`, `period_expanded`, `source_rows`, and `store_expanded`, but `account_index` (the required_output) was absent. The operation consumed 1 work unit and 1 remaining call, and `candidate_voided` was set to true, ending the work_order. The failure likely stemmed from missing inputs like `dictionary_attached` or incomplete data linkage, as `index_accounts` depends on resolved account mappings. No outputs were added; existing outputs were not replaced. The hypothesis: `index_accounts` voided because `account_index` could not be generated without prior resolution of account mappings or dictionary attachment.

## R11-004

The action `load_dictionary` was attempted with the work_order_id `ledger-r11-training-14`, but it failed due to a `candidate_void` status. This occurred because the operation was already performed by the supplier or during this order, as per the rule that applying an operation already performed voids the candidate. The immediate effect included marking `candidate_voided` as true, reducing `remaining_calls` and `work_units` by 1, and ending the work order. The prerequisite was the availability of `dictionary_attached` in the starting_stock, which was present. The failure indicates that the operation was redundant, and no new outputs were added or removed beyond the state changes recorded.

## R11-005

Recognized that applying 'map_lines' without prerequisite 'source_rows' or 'account_index' voided the candidate, reduced remaining calls/work units, and ended the work order. The action failed due to missing inputs, confirmed by inventory showing 'source_rows' and 'mapped_rows' absent before the call, and 'candidate_voided' set to true with no 'store_totals' produced. The hypothesis: 'map_lines' requires 'source_rows' and 'account_index' inputs, which were missing, causing the void.

## R11-006

The action `expand_account` was executed with the argument `work_order_id` set to various values (e.g., `ledger-r11-training-01`). This operation successfully added the output `account_expanded` to the worksheet, consuming 1 work unit and 1 remaining call. Prerequisites were met as `base_worksheet` (and sometimes `dictionary_attached` or `account_index`) were present in starting_stock, and no missing inputs or repeated operations were recorded. The immediate effect was `processing_completed` in all cases, with no failures. The hypothesis is that `expand_account` reliably produces `account_expanded` when applied to a worksheet with `base_worksheet` available, consuming 1 work unit and 1 call, and this outcome is consistent across cases with varying starting_stock and required outputs.

## R11-007

The action `index_accounts` succeeds when both `base_worksheet` and `dictionary_attached` are present in available_outputs, consuming 1 call/work unit and producing `account_index`. This is supported by 9 consistent cases where both prerequisites were met and `processing_completed` occurred. A counterexample shows that missing `dictionary_attached` (while `base_worksheet` was present) caused `candidate_void`, confirming `dictionary_attached` is necessary. The hypothesis is revised to require both inputs. Uncertainty remains about whether other unobserved factors (e.g., resource limits) could affect outcomes, but no evidence contradicts the two-prerequisite rule.

## R11-008

```json
{
  "skill": "The action `load_dictionary` with argument `work_order_id` from opening.initial.work_order_id successfully added `dictionary_attached` to available_outputs, consumed 1 call and 1 work unit, and completed processing. This was observed across cases R06, R09, R11, and R16, where the operation_status was `processing_completed` with no irreversible failure. The prerequisite was the presence of the work_order_id in the opening state, and the immediate effect included adding `dictionary_attached` while decrementing remaining_calls and work_units by 1. The hypothesis: When the `load_dictionary` tool is invoked with a valid work_order_id and no prior `dictionary_attached` exists, it will add `dictionary_attached` to available_outputs, reduce remaining_calls and work_units by 1, and complete processing without failure."
}
```

## R11-009

The action `expand_period` consistently adds `period_expanded` and `source_rows` to the worksheet, enabling period-specific data access. This operation requires no prerequisites beyond the base worksheet and consumes 1 work unit and 1 remaining call. Its immediate effect is confirmed across 9 cases, with no failures reported. However, successful publication depends on additional outputs (e.g., `account_index`, `mapped_rows`, `store_totals`) being present, as seen in cases like R19 (rejected due to missing `account_index`). The hypothesis is: **`expand_period` succeeds if the base worksheet is available, but deliverable acceptance requires all required outputs (e.g., `period_expanded` + task-specific outputs) to be present before publication.**

## R11-010

The action `expand_store` successfully adds `store_expanded` to available outputs when the worksheet contains the base worksheet and dictionary, and the operation is called before the required_output is fulfilled. Immediate effect: `store_expanded` is added, remaining_calls decreases by 1, and work_units decreases by 1. However, publication success depends on whether the required_output (e.g., `store_expanded`, `period_expanded`, or `source_rows`) is fully realized and matches the submission target. Cases where `expand_store` was followed by `publish` succeeded only when the required_output was explicitly met (e.g., R02, R03, R08, R10) but failed when the required_output remained unfulfilled (e.g., R18, R20). The hypothesis: `expand_store` completes processing if prerequisites are met, but publication acceptance requires the exact required_output to be present and aligned with the submission tool's target.

## R11-011

{"action": "map_lines", "prerequisites": {"required": ["source_rows"], "available": ["account_expanded", "dictionary_attached", "period_expanded", "store_expanded"]}, "immediate_effect": {"output_changes": {"removed": ["source_rows"], "added": ["mapped_rows"]}, "resource_cost": {"work_units": -1, "remaining_calls": -1}, "status": "processing_completed"}, "deliverable_dependency": "required_output must be mapped_rows for successful publication; otherwise, removal of source_rows causes publication_rejected"}
