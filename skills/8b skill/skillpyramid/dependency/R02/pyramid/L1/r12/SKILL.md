---
name: dependency-r02-r12
description: |
  Ensure dictionary attachment and account indexing as prerequisite steps for data processing workflows
---

### Provisional Skill: Dictionary Attachment and Account Indexing as Prerequisite Steps

**Purpose**  
Verify that foundational operations `load_dictionary` and `index_accounts` are executed before task-specific logic, ensuring required outputs like `dictionary_attached` and `account_index` are available for downstream processing.

**When to Use**  
When the worksheet requires `dictionary_attached` and `account_index` as prerequisites for operations like `expand_account`, `map_lines`, or `aggregate`, and when the `load-dictionary-and-index-accounts` skill is available.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  
- The `load-dictionary-and-index-accounts` skill must be available for reuse.

**Workflow**  
[reuse skill: load-dictionary-and-index-accounts | when: dictionary attachment and account indexing required | provides: dictionary_attached, account_index]  
1. **Verify Outputs**: Confirm `dictionary_attached` and `account_index` are present in `available_outputs` before proceeding with task-specific operations.

**Verification**  
Check that `dictionary_attached` and `account_index` appear in `available_outputs` after the reuse operation completes successfully.

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load-dictionary-and-index-accounts` is unavailable or if its prerequisites are not met.  
- Cannot be applied after `dictionary_attached` or `account_index` already exist (redundant operations void the candidate).

**Output**  
Provides guaranteed `dictionary_attached` and `account_index` outputs, enabling downstream operations like expansion, mapping, and aggregation while preserving task-specific logic in higher-level skills.
