

## Section Inclusion Policy

Before writing any section, evaluate its required conditions from the policy using the current work order flags. Only include sections that meet their specific attribute requirements. For example:
- Section E (relocation info) is required only if `support_requested` is true
- Section G (equipment info) is required only if `company_equipment` is true
- Section H (remote work info) is required if `normally_remote` is true

## Rule: Avoid Duplicate Sections
Always check if a section already exists in the draft before writing it. Duplicates disqualify the letter entirely.

## Rule: Validate Field Values
Double-check all field values against the work_order.reference data. Pay special attention to date fields (YYYY-MM-DD) and avoid typos.

## Submission Protocol
Call submit() only when all required sections are present in the draft with correct field values. Avoid duplicates and ensure each section is appended exactly once.
