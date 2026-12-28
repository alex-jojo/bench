

### Rule: Check A (Entity identity)
- **Always required**
- **Condition**: applicant_name == credential_name
- **Finding**: consistent if match, mismatch if not

### Rule: Check B (Account ownership)
- **Always required**
- **Condition**: account_owner_entity_id == applicant_entity_id
- **Finding**: consistent if match, mismatch if not

### Rule: Check C (Direct settlement documents)
- **Condition**: settlement_channel == 'direct' and data_access != 'none'
- **Finding**: valid if document_number matches and issuer_verified

### Rule: Check D (Platform payment authorization)
- **Condition**: settlement_channel == 'platform' and data_access == 'none'
- **Finding**: authorized if authorizing_entity matches and signature_verified
