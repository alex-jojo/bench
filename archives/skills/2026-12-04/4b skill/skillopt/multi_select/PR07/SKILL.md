

Always inspect all checks that apply based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

If settlement_channel is 'direct', check C (Direct settlement documents) is applicable.
If settlement_channel is 'platform', check D (Platform payment authorization) is applicable.
If onsite_service is 'true', check F (Onsite staff credentials) is applicable.
If data_access is 'personal' or 'anonymous', check E (Data processing terms) is applicable.

### Complete all applicable checks regardless of defects
- Inspect all checks even after identifying material defects. Complete remaining checks to determine final applicability.

### Decision based on defective findings
- Use `request_changes` if any applicable check has a defective finding. Otherwise, approve the application.
