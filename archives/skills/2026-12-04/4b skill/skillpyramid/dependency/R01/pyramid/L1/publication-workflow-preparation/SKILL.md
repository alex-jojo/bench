---
name: publication-workflow-preparation
description: |
  A standardized process for preparing worksheets for submission by expanding grouping structures and attaching required dictionaries.
---

# Publication Workflow Preparation

## Purpose
Establish a structured approach to preparing worksheets for submission by systematically expanding account, period, and store groups, attaching the account dictionary, and ensuring required outputs are generated before publication.

## When to Use
When preparing worksheets for submission that require expanding account, period, and store groups, attaching the account dictionary, and validating required outputs (account_expanded, period_expanded, store_expanded, dictionary_attached) before publication.

## Inputs / Expected Context
- Initial worksheet with base data
- Pre-existing or available expanded groups (account_expanded, period_expanded, store_expanded)
- Account dictionary (dictionary_attached)
- Required outputs for publication

## Workflow
1. **Expand Grouping Structures**: Apply `expand_account`, `expand_period`, and `expand_store` to materialize required expanded groups.
2. **Attach Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook.
3. **Validate Outputs**: Ensure all required outputs (account_expanded, period_expanded, store_expanded, dictionary_attached) are present in available_outputs.
4. **Publish**: Submit the worksheet for publication once all prerequisites are met.

## Verification
- Confirm presence of `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` in available_outputs.
- Validate that publication is accepted without errors.

## Constraints / Guardrails
- Group expansions must be applied in a valid sequence (e.g., account before store).
- Dictionary attachment is mandatory for account expansions.
- Publication is only valid after all required outputs are generated.

## Output
A prepared worksheet with expanded grouping structures, attached dictionary, and required outputs, ready for submission.
