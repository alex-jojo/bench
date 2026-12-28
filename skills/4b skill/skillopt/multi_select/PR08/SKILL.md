

### Check C: Direct settlement documents
- **Applicable** if `settlement_channel` is 'direct'.
- **Not applicable** if `settlement_channel` is 'platform' or 'direct' is not present.

### Check D: Platform payment authorization
- **Applicable** if `settlement_channel` is 'platform'.
- **Not applicable** if `settlement_channel` is 'direct' or 'platform' is not present.

### Check E: Data processing terms
- **Applicable** if `data_access` is 'personal' or 'anonymous'.
- **Not applicable** if `data_access` is 'none'.

### Check F: Onsite staff credentials
- **Applicable** if `onsite_service` is 'true'.
- **Not applicable** if `onsite_service` is 'false'.
