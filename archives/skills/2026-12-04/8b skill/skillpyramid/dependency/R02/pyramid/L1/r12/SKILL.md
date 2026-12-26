---
name: dependency-r02-r12
description: |
  Ensure dictionary is attached before account indexing to prevent failure.
---

# Dependency R02-R12: Account Indexing with Dictionary Attachment

## Purpose
Guarantee the account dictionary is attached before executing `index_accounts` to avoid irreversible failures when generating `account_index`.

## When to Use
- The deliverable explicitly requires `account_index`.
- The worksheet contains the base batch (`starting_stock`).
- No prior dictionary attachment has been performed.

## Inputs / Expected Context
- A worksheet with the supplier's base batch (`starting_stock`).
- A target output of `account_index`.
- Sufficient work units to execute `load_dictionary` and `index_accounts`.

## Workflow
1. **Check Deliverable**: Confirm the target output is `account_index`.
2. **Reuse Expand Group**: [reuse skill: expand-group-to-expanded-output | when: account_expanded | provides: expanded account data]
3. **Attach Dictionary**: Call `load_dictionary` to attach the account dictionary to the workbook.
4. **Index Accounts**: Execute `index_accounts` to build the batch index linking source accounts to supplier record keys.
5. **Verify Completion**: Confirm `account_index` is generated and no prerequisites are missing.

## Verification
- Ensure `dictionary_attached` is present after `load_dictionary`.
- Validate `account_index` is produced without voiding the candidate.

## Constraints / Guardrails
- **Mandatory Prerequisite**: `load_dictionary` must precede `index_accounts` to avoid irreversible failure.
- **No Overlap**: This skill only applies to `account_index` deliverables; other expanded outputs use `expand-group-to-expanded-output`.
- **Irreversible Failure**: Missing dictionary attachment or premature `index_accounts` invocation voids the candidate.

## Output
The worksheet containing the `account_index` deliverable with the dictionary properly attached.
