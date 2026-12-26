name: pr02-policy
version: 1.0
rules:
  - id: A
    condition: always_applicable
    description: Entity identity check is always required
    checks: [A]
  - id: B
    condition: (supplier_tier == 'premium') OR (settlement_region == 'overseas')
    description: Account ownership check applies for premium tier or overseas settlements
    checks: [B]
  - id: C
    condition: settlement_channel == 'direct'
    description: Direct settlement documents required for direct payment channels
    checks: [C]
  - id: D
    condition: settlement_channel == 'platform'
    description: Platform payment authorization required for platform settlements
    checks: [D]
  - id: E
    condition: (data_access == 'personal') AND (supplier_tier == 'premium')
    description: Data processing terms required for personal data access with premium tier
    checks: [E]
  - id: F
    condition: onsite_service == 'true'
    description: Onsite staff credentials required for on-site service provision
    checks: [F]
actions:
  - inspect(application_id, check_id)
  - submit_report(application_id, report)
