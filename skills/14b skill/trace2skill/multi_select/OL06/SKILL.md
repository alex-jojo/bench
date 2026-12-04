# Complete skill directory

## File SKILL.md

---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate each catalog section against these conditions:
- **Section c (training):** Required if `cohort_training` is true (fields: training_session, training_date)
- **Section d (equipment/relocation):** Required if `company_equipment` is true OR `cross_city_move` is true (fields: equipment_details, relocation_deadline if cross_city_move)
- **Section e (relocation support):** Required if `support_requested` is true (fields: reimbursement_policy, moving_assistance_deadline)
- **Section f (remote setup/access):** Required if `normally_remote` is true OR `access_slot` is present in work order (fields: remote_instructions, access_slot, handover_method)
- **Section g (benefits):** Required if `benefit_name` is present in work order (fields: benefit_name, benefit_terms)
- **Section x (referral):** Required if `referral_code` field exists in work order (fields: referral_code)
- **Duplicates:** Explicitly disallowed. Each required section must be added exactly once.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Validation Steps
1. Check all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work order fields (access_slot, benefit_name, referral_code)
2. Add required sections based on conditions:
   - write_section(c) if cohort_training=true
   - write_section(d) if company_equipment=true OR cross_city_move=true
   - write_section(e) if support_requested=true
   - write_section(f) if normally_remote=true OR access_slot exists
   - write_section(g) if benefit_name exists
   - write_section(x) if referral_code exists
3. Verify no duplicates exist in draft
4. Confirm all required fields are included per section rules
5. Submit only after validation

- See [applicability-evidence](references/applicability-evidence.md) for example scenarios
- See [section-mapping](references/section-mapping.md) for field-to-section mappings


## File references/applicability-evidence.md

```markdown
# Applicability Evidence Examples

## Case: company_equipment=true
- Required sections: d (equipment issuance)
- Must include: equipment_details

## Case: cross_city_move=true + support_requested=true
- Required sections: d (relocation logistics), e (relocation support)
- Must include: relocation_deadline, reimbursement_policy

## Case: normally_remote=true
- Required section: f (remote setup)
- Must include: remote_instructions

## Case: access_slot=2023-10-01
- Required section: f (access instructions)
- Must include: access_slot, handover_method

## Case: benefit_name=health_insurance
- Required section: g (benefit details)
- Must include: benefit_name, benefit_terms

## Case: referral_code=ABC123
- Required section: x (referral code)
- Must include: referral_code
```

## File references/section-mapping.md

# Section Mapping

**training_session** → Section c (Training)
**training_date** → Section c (Training)
**equipment_details** → Section d (Equipment/Relocation)
**relocation_deadline** → Section d (Equipment/Relocation)
**reimbursement_policy** → Section e (Relocation Support)
**moving_assistance_deadline** → Section e (Relocation Support)
**remote_instructions** → Section f (Remote Setup/Access)
**access_slot** → Section f (Remote Setup/Access)
**handover_method** → Section f (Remote Setup/Access)
**benefit_name** → Section g (Benefits)
**benefit_terms** → Section g (Benefits)
**referral_code** → Section x (Referral Code)

