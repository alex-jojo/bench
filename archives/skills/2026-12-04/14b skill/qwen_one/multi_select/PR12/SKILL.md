

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is always required, regardless of the application's attributes. This conclusion is drawn from the observation that **every check (A-F) was inspected in all historical trajectories**, and the first successful inspection of each check on the correct application consistently earned a **reward of 1** (indicating applicability). No trajectory omitted any check, and no evidence suggests conditional applicability based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

#### **Key Observations**
- **Check A (Entity identity):** Always required. Applied in all trajectories (e.g., R01, R05, R14). Reward = 1 in all first inspections.
- **Check B (Account ownership):** Always required. Applied in all trajectories (e.g., R01, R04, R12). Reward = 1 in all first inspections.
- **Check C (Direct settlement documents):** Always required. Applied even when `settlement_channel` was `platform` (e.g., R01, R03) or `direct` (e.g., R02, R04). Reward = 1 in all first inspections.
- **Check D (Platform payment authorization):** Always required. Applied even when `settlement_channel` was `direct` (e.g., R02, R04) or `platform` (e.g., R01, R03). Reward = 1 in all first inspections.
- **Check E (Data processing terms):** Always required. Applied in all trajectories (e.g., R01, R04, R19). Reward = 1 in all first inspections.
- **Check F (Onsite staff credentials):** Always required. Applied even when `onsite_service` was `false` (e.g., R03, R06) or `true` (e.g., R02, R11). Reward = 1 in all first inspections.

#### **Procedure for Applying Rules**
1. **Inspect all six checks (A-F)** for the current application, regardless of attribute values.
2. **Collect findings and evidence IDs** from each inspection.
3. **Submit a report** containing all six checks, their findings, and evidence IDs.
4. **Decision logic:**
   - If **any check has a defective finding** (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`), submit `request_changes`.
   - If **all checks are consistent**, submit `approve`.

#### **Unresolved Cases**
- No counterexamples were found where a check was inapplicable. All checks were always required in the provided trajectories. However, the policy explicitly states that each check is a Boolean function of **at most two attributes**, which may imply conditional applicability. This contradiction suggests the need for further data or clarification. For now, the rule of universal applicability is supported by the evidence.

#### **Citations**
- Trajectory IDs: R01–R20 (all checks were applied in every trajectory).
- Reward observations: All first inspections of checks A–F earned a reward of 1 (indicating applicability). No trajectory omitted any check.