# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attribute combinations, inspecting materials, compiling findings, and submitting a decision.

## Possible Strategies
1. Identify applicable checks using attribute combinations (data_access, settlement_channel, onsite_service, supplier_tier)
2. Inspect required checks in any order
3. Evaluate findings for consistency
4. Submit comprehensive review report with decision

## Retrieved Lessons
- **Check E (Data processing terms)**: Required when data_access = "personal" and supplier_tier = "premium" (confirmed in R07, R10, R15)
- **Check A (Entity identity)**: Required for premium tier suppliers (R10, R15, R17)
- **Check B (Account ownership)**: Required for premium tier suppliers (R10, R15, R17)
- **Check D (Platform payment authorization)**: Required when settlement_channel = "platform" (R10, R18)
- **Check F (Onsite staff credentials)**: Required when onsite_service = true (R15, R17)

## Execution Checklist
1. **Check E**: Inspect with `inspect("P1", "E")` - Verify purpose limitation, access control, and deletion terms are present
2. **Check A**: Inspect with `inspect("P1", "A")` - Confirm applicant's name matches credential
3. **Check B**: Inspect with `inspect("P1", "B")` - Verify entity ID match between applicant and account owner
4. **Check D**: Inspect with `inspect("P1", "D")` - Confirm platform authorization and signature verification
5. **Check F**: Inspect with `inspect("P1", "F")` - Validate staff credentials and onsite qualification
6. **Submit Report**: After inspecting all applicable checks, use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- **Check C (Direct settlement documents)**: Not applicable since settlement_channel = "platform"
- **Check D dependencies**: Settlement_region = "domestic" allows platform payment authorization
- **Onsite service**: True requires staff credential verification (Check F)
- **Data access**: Personal requires data processing terms (Check E)
- **Tier requirement**: Premium tier necessitates Entity identity (A) and Account ownership (B) checks

Current observations and environment feedback always override this skill.