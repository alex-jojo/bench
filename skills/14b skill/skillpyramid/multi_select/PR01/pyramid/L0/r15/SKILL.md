---
name: multi-select-pr01-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from Trajectory R15)
1. **Check A (Entity identity)** applies when:
   - The applicant's name matches the credential name (observed in R15, step 3 with `applicant_name == credential_name`).

2. **Check B (Account ownership)** applies when:
   - The applicant's entity ID matches the account owner's entity ID (observed in R15, step 2 with `applicant_entity_id == account_owner_entity_id`).

3. **Check D (Platform payment authorization)** applies when:
   - The settlement_channel is `platform` (observed in R15, step 1 with `settlement_channel == "platform"` and `signature_verified == true`).

#### Unresolved Cases
- **Check C (Direct settlement documents)**, **E (Data processing terms)**, and **F (Onsite staff credentials)** were not inspected in this trajectory. No evidence establishes their applicability conditions.
- **Check B** and **Check A** may depend on other attributes (e.g., `supplier_tier` or `data_access`) not tested here. Their current applicability is tied to entity ID/name matches, but this may not be exhaustive.
- **Check D** depends on `settlement_channel == "platform"`, but the policy may require additional attributes (e.g., `settlement_region`) to be evaluated.

#### Untested Possibilities
- **Check C** might apply when `settlement_region == "domestic"` and `settlement_channel == "direct"`, but this is speculative.
- **Check E** could depend on `data_access == "personal"` or `supplier_tier == "premium"`, but no evidence confirms this.
- **Check F** may apply if `onsite_service == true`, but this case had `onsite_service == false`.

#### Policy Constraints
- Each check applies based on **at most two attributes** (e.g., `settlement_channel` for D, entity ID/name matches for A/B).
- **No single example** (like R15) can confirm universal rules. For instance, Check B might always apply if entity IDs match, but this requires testing across applications.

#### Procedure for Future Applications
1. **Inspect Check A** if `applicant_name` is provided and needs verification against a credential.
2. **Inspect Check B** if `applicant_entity_id` and `account_owner_entity_id` are available.
3. **Inspect Check D** if `settlement_channel == "platform"` and signature verification is required.
4. **Skip untested checks** (C, E, F) unless their attributes (e.g., `data_access`, `onsite_service`) are relevant.
5. **Submit a report** with findings from applicable checks. Use `approve` only if all applicable checks are `consistent`; otherwise, use `request_changes`.

#### Cited Evidence
- **Trajectory R15**: Steps 1–4 confirm applicability of A, B, D under observed conditions. No evidence for C, E, F.
