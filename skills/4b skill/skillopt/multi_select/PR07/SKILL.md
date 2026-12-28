

Check A (Entity identity) is always applicable.
Check B (Account ownership) is always applicable.

Check C (Direct settlement documents) is applicable if settlement_channel is 'direct'.
Check D (Platform payment authorization) is applicable if settlement_channel is 'platform'.

Check E (Data processing terms) is applicable if data_access != 'none'.
Check F (Onsite staff credentials) is applicable if onsite_service is 'true'.

All checks must be included if applicable, regardless of findings. No check is excluded based on findings alone.

If Check B's finding is consistent, decision is approve; if account_owner_mismatch, decision is request_changes.
