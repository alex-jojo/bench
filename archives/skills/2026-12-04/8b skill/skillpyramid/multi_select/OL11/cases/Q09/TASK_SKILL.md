# Onboarding Letter Preparation for OL11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and submit the completed letter with correct field values.

## Possible Strategies
1. Identify required sections using the policy rules tied to `cross_city_move` and `support_requested` flags.
2. Write each required section with exact field values from the reference data.
3. Submit the letter only after all required sections are correctly included.

## Retrieved Lessons
- **Section 'a' (Position & Start Date)**: Always required (retrieved from multi-select-ol11-r01/r05).
- **Section 'b' (Contact Info)**: Always required (retrieved from multi-select-ol11-r01/r05).
- **Section 'd' (Handover Method & Date)**: Required when `cross_city_move` is true (retrieved from multi-select-ol11-r02/r09).
- **Section 'e' (Relocation Details)**: Required when `cross_city_move` or `support_requested` is true (retrieved from multi-select-ol11-r01/r09).
- **Section 'f' (Access Slot)**: Required when `normally_remote` is false (retrieved from multi-select-ol11-r05/r09).

## Execution Checklist
1. **Write Section 'a'**: Use `position` and `start_date` from the reference.  
   - Fields: `position: "Project Analyst"`, `start_date: "2027-03-08"`.
2. **Write Section 'b'**: Use `contact_name` and `contact_email` from the reference.  
   - Fields: `contact_name: "Alex Reed"`, `contact_email: "alex.reed@example.org"`.
3. **Write Section 'd'**: Use `handover_method` and `handover_date` from the reference.  
   - Fields: `handover_method: "desk pickup"`, `handover_date: "2027-03-05"`.
4. **Write Section 'e'**: Use `relocation_contact` and `relocation_deadline` from the reference.  
   - Fields: `relocation_contact: "Jo Vale"`, `relocation_deadline: "2027-03-15"`.
5. **Write Section 'f'**: Use `access_slot` and `benefit_name` from the reference.  
   - Fields: `access_slot: "2027-03-08 11:00 UTC"`, `benefit_name: "book voucher"`.
6. **Submit**: Call `submit()` only after all sections are written correctly.

## Cautions
- Incorrect field values (e.g., wrong `relocation_contact`) will invalidate the letter, even with correct sections.
- Duplicate sections or extra sections (e.g., section 'c' for training) will result in zero credit.
- Reserve `submit()` for the final step; premature submission fails the task.
- The policy strictly enforces exact field values from the reference; inferred or generic values are invalid.

Current observations and environment feedback always override this skill.