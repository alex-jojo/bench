# L1 Skill Library

## PR05-001

The original condition for Check C (Direct settlement documents) is contradicted by multiple counterexamples where it was applied (reward 1) despite settlement_channel being 'direct'. This suggests Check C may apply regardless of settlement_channel or under different conditions, but the exact revised rule remains uncertain due to insufficient evidence.

## PR05-002

The L1 skill for this bucket identifies that each check's applicability is determined by specific combinations of the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). For example, check D (Platform payment authorization) applies only when settlement_channel is 'platform' (not 'direct'), as seen in cases where settlement_channel was 'direct' and the reward was 0. Check C (Direct settlement documents) applies when settlement_channel is 'direct' and settlement_region is 'domestic', as its reward was 0 in a case with 'overseas' settlement_region. Data_access 'personal' consistently triggers checks like E (Data processing terms), while onsite_service 'true' may require check F (Onsite staff credentials). The skill emphasizes that checks are conditionally required based on attribute pairs, not attribute names alone, and that rewards (0/1) reflect applicability during inspection, even if findings are 'consistent'.

## PR05-003

The L1 skill identifies that check E (Data processing terms) is inapplicable when data_access is 'none' or 'anonymous', as observed in two cases with reward 0 for check E despite consistent findings. Other checks (A-F) lack sufficient condition data from the provided bucket, as their applicability patterns remain undetermined due to limited attribute variations and overlapping outcomes.

## PR05-004

Check F (Onsite staff credentials) is not applicable when onsite_service is false, as evidenced by three cases (R02, R03, R18) where inspections of F returned reward 0 despite consistent findings (employer_entity_id matched applicant_entity_id and qualification_valid was true). This aligns with the policy that checks depend on at most two attributes, and since onsite_service=false in all cases, F is never required. Other checks like A (entity identity) and B (account ownership) are consistently applied, while C (direct settlement documents) is required when settlement_channel=direct (R03 defect), D (platform payment authorization) when settlement_channel=platform (R18), and E (data processing terms) when data_access=personal (R02, R03) or anonymous (R18).

## PR05-005

Check A (Entity identity) applies when the applicant's name matches the credential name. Historical data shows it is required for all supplier applications, with consistent findings (reward 1) when names match and defects when they do not. The check operates independently of other attributes and was always inspected regardless of application context. The current application has no evidence of a name mismatch, so the reward is 1.

## PR05-006

Check B (Account ownership) is always required, as it consistently applies across all application scenarios regardless of the supplier's attributes. The check compares the applicant's entity ID with the account owner's entity ID, and it is performed in every case, indicating it is a mandatory part of the review process for all supplier applications.

## PR05-007

Check C (Direct settlement documents) applies when settlement_channel is direct, requiring document validity on the application date. Check E (Data processing terms) is required if data_access is personal or anonymous. Check F (Onsite staff credentials) is triggered when onsite_service is true. Checks A and B are always required, while D (Platform payment authorization) and others depend on settlement_region and supplier_tier, though their exact conditions remain less clear from the provided data.

## PR05-008

The applicable checks for the supplier application are determined by specific attributes: Check A (Entity identity) is always required. Check B (Account ownership) applies when data_access is not 'none'. Check C (Direct settlement documents) is not applicable in observed cases but may apply when settlement_channel is 'direct'. Check D (Platform payment authorization) is always required since settlement_channel is 'platform'. Check E (Data processing terms) applies when data_access is not 'none'. Check F (Onsite staff credentials) applies when onsite_service is 'true'. These conditions are derived from patterns in historical inspections where checks were applied based on attributes like data_access, settlement_channel, and onsite_service.

## PR05-009

Check E (Data processing terms) is required only when data_access is 'personal,' as counterexamples show it was inapplicable for 'none' or 'anonymous' data access. Other checks depend on specific attributes: A/B on entity identity/account ownership, C/D on settlement channel/document validity, and F on onsite service/staff credentials. The initial claim of E's universality is revised based on counterexamples where data_access ≠ 'personal' led to reward 0.

## PR05-010

Check F (Onsite staff credentials) is always required when onsite_service is true, which is consistently true across all cases. It does not depend on other attributes like settlement_region, settlement_channel, data_access, or supplier_tier, as it is applied in all scenarios where onsite_service is true, regardless of these factors.
