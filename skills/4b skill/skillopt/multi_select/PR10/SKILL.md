

Ordered decisions:
- If settlement_channel is 'direct', check C is always applicable
- If data_access is not 'none', check E is always applicable
- If onsite_service is 'true', check F is always applicable
- If settlement_channel is 'platform', check D is always applicable
- If account_owner_entity_id matches applicant_entity_id, check B is always applicable
- If applicant_name matches credential_name, check A is always applicable

### Check C: Direct settlement documents
- If settlement_channel == 'direct' → applicable (reward 1)
- Else → inapplicable (reward 0)
- If settlement_channel == 'direct' and data_access == 'none' → applicable (reward 1)

### Check D: Platform payment authorization
- If settlement_channel == 'platform' → applicable (reward 1)
- Else → inapplicable (reward 0)
- If settlement_channel == 'platform' and supplier_tier == 'premium' → applicable (reward 1)

### Check E: Data processing terms
- If data_access != 'none' and terms_present contains 'purpose_limitation', 'access_control', and 'deletion' → applicable (reward 1)
- If data_access == 'personal' and terms_present contains 'purpose_limitation', 'access_control', and 'deletion' → applicable (reward 1)
