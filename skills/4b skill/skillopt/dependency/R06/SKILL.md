

If an operation is already performed (e.g., aggregate) and applied again, then the candidate is voided.

If required_output is 'store_totals', then call 'aggregate' and publish.

If required_output is store_expanded, then expand_store must be called. Otherwise, publication is rejected.

If required_output is 'account_expanded', then call 'expand_account' and publish.
