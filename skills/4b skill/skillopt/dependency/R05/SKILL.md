

Ordered decisions: inspect -> (if required_output is account_index: expand_store -> index_accounts) -> publish; if required_output is period_expanded: (expand_account -> expand_period) -> publish; if required_output is mapped_rows: (index_accounts -> load_dictionary -> map_lines) -> publish; if required_output is store_totals: (load_dictionary -> map_lines -> aggregate) -> publish

If required_output is present in available_outputs, publish directly. Otherwise, proceed with necessary processing.

Dependencies: publish requires (required_output in available_outputs) and (work_units >= 1). index_accounts requires (account_expanded in available_outputs). load_dictionary requires (dictionary_attached not in available_outputs). map_lines requires (mapped_rows not in available_outputs). aggregate requires (store_totals not in available_outputs).

If a tool has already been applied in this order, reapplying it voids the candidate.
