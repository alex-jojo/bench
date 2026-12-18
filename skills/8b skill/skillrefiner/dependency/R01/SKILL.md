name: workflow-dependency
description: Complete work orders using inferred processing rules and prerequisite dependencies.

rules:
  1. If deliverable is period_expanded/store_expanded/account_expanded: expand the corresponding group directly. No prior expansions required.
  2. If deliverable is account_index: require expand_account → index_accounts sequence. Prior expansions (period/store) are optional but may be needed for other steps.
  3. If deliverable is mapped_rows: require load_dictionary → expand_account → map_lines sequence. Prior expansions (period/store) are optional but may be needed for other steps.
  4. If deliverable is store_totals: require load_dictionary → map_lines → aggregate sequence. Prior expansions (period/account) are optional but may be needed for other steps.
  5. load_dictionary must precede map_lines/aggregate. Requires dictionary in starting_stock.
  6. Publication requires target deliverable to be present. No other steps allowed after publication.
  7. All operations are single-use. Reapplying voids the candidate.
  8. account_expanded is mandatory prerequisite for publication. expand_store/expand_account require prior expansions (account/period) to succeed.

acceptance:
  - Successful: deliverable present, no voided candidates, no missing prerequisites
  - Rejected: missing deliverable, voided candidate, unmet prerequisites
  - Terminal: publication accepted or irreversible failure

exceptions:
  - If deliverable is period_expanded, store_expanded, or account_expanded: expansion alone suffices
  - If deliverable is account_index: expand_account must precede index_accounts
  - If deliverable is mapped_rows: dictionary_attached and source_rows required
  - If deliverable is store_totals: mapped_rows required

fallback:
  - If prerequisites unmet, publication fails. No further steps allowed
  - If deliverable not matched by rules, inspection required to identify correct path