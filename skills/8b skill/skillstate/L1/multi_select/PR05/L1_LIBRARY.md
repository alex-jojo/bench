# L1 Skill Library

## PR05-001

The L1 skill involves inspecting supplier applications using checks based on combinations of up to two attributes. Check C (Direct settlement documents) is applicable when settlement_region is overseas and settlement_channel is platform, but it was marked inapplicable (reward 0) in multiple cases, yet still included in reports. Check E (Data processing terms) requires data_access and supplier_tier, with consistent findings when terms like access_control and deletion are present. Account ownership (Check B) is critical for standard-tier suppliers, while onsite_service and data_access influence checks A and F. The decision to approve or request changes depends on findings, even if some checks are inapplicable. All applicable checks are reported, and the final decision is based on aggregated findings across all inspected checks.

## PR05-002

The L1 skill identifies that check D (Platform payment authorization) is not applicable when the settlement_channel is 'direct', as evidenced by three historical cases (R02, R03, R14) where inspecting check D returned a reward of 0 despite varying settlement_region and onsite_service values. This suggests the check depends on the settlement_channel being 'platform' rather than 'direct'. The policy implies check D applies only when payments are processed through a platform, not directly, aligning with the observed non-applicability in all inspected cases with direct settlement channels.

## PR05-003

Check E (Data processing terms) is not applicable when data_access is 'none' or 'anonymous', regardless of supplier_tier. It is required only when data_access is 'personal'. In the observed cases, both applications had data_access set to 'none' (premium tier) and 'anonymous' (standard tier), leading to check E being inapplicable (reward 0). This aligns with the policy that check E depends on data_access being 'personal' to trigger applicability. Other checks (e.g., A, B, D, F) were applied based on distinct attribute combinations, but check E's applicability is strictly tied to data_access values.

## PR05-004

The L1 skill identifies that check F (Onsite staff credentials) is inapplicable when onsite_service is false, as observed in all three cases (R02, R03, R18) where onsite_service was consistently false. This aligns with the policy that checks depend on at most two attributes, and since onsite_service is false, check F does not apply. Other checks like E (Data processing terms) are consistently applicable across data_access types (personal/anonymous), while checks B (Account ownership) and A (Entity identity) are always required. The reward 0 for check F in all cases confirms its non-applicability under these conditions.

## PR05-005

Check A (Entity identity) is always applicable and requires comparing the applicant's name with the credential name. The finding is 'consistent' if they match, leading to an 'approve' decision, or 'subject_identity_mismatch' if they differ, requiring 'request_changes'. This check is independent of other attributes like settlement_region, data_access, or supplier_tier, and is performed in all 20 historical cases with a reward of 1, indicating universal applicability.

## PR05-006

Check B (Account ownership) is always required. It is applicable if the applicant's entity ID matches the account owner's entity ID, resulting in a consistent finding. If they do not match, the finding is account owner mismatch. This check is performed regardless of other attributes, ensuring alignment between the applicant and account owner identities.

## PR05-007

Check C (Direct settlement documents) is applicable if the settlement_channel is 'direct'. This is determined by the policy observed across historical records, where all instances with a 'direct' settlement_channel resulted in a reward of 1, indicating applicability. Other attributes like settlement_region, data_access, onsite_service, and supplier_tier do not influence the applicability of check C. The consistent pattern across 10 cases confirms this condition.

## PR05-008

Check D (Platform payment authorization) is always applicable when the settlement_channel is 'platform', regardless of settlement_region or supplier_tier. It requires verifying that the authorized_entity_id matches the applicant_entity_id and the signature is verified. In all 10 cases, this check was successfully applied with 'consistent' findings, indicating the authorizing entity and signature verification were valid. The reward for this check was consistently 1 across all instances, confirming its applicability whenever the payment channel is platform-based.

## PR05-009

Check E (Data processing terms) is applicable when the supplier's data_access is set to 'personal', as observed across all inspected cases. The presence of 'purpose_limitation', 'access_control', and 'deletion' terms in the material is consistently verified, leading to a 'consistent' finding. This check is always required when data_access is 'personal', regardless of other attributes like settlement_region or supplier_tier. No defects were found in this check across the cases, and it was rewarded in all instances where inspected.

## PR05-010

The L1 skill identifies that check F (Onsite staff credentials) is consistently applied across all applications, with a reward of 1 in 8/9 cases. Key patterns include: 7/9 applications have settlement_region: overseas, where check F findings vary (consistent in 5/7, onsite_qualification_invalid in 2/7). Settlement_channel: direct (5/9) and platform (4/9) do not directly correlate with check F outcomes. Data_access: personal (4/9) and anonymous (3/9) show no direct link to check F results. Onsite_service is always true (9/9). Supplier_tier: standard (5/9) and premium (4/9) do not affect check F applicability. Cases R05, R09, R15, and R19 show check F as critical, with findings dependent on employer_entity_id and qualification_valid fields. Missing values in previous_observations and state fields are treated as unknown, with 7/9 applications requiring check F completion before submission.
