

## Section Inclusion Policy

Before writing any section, evaluate the work order flags against the catalog's inclusion rules. For example:
- Include training section (c) if `cohort_training` is true
- Include equipment section (g) if `company_equipment` is true
- Include relocation support section (h) if `support_requested` is true

## Execution Strategy

1. Begin with sections a and b using fields from the work order
2. Evaluate flags to determine conditional sections (c, d, e, f)
3. Write each required section exactly once with correct field values
4. Submit only when all required sections are correctly appended

## Reference Fidelity
Always copy field values directly from the reference data without modification when using write_section, ensuring exact matches with the required values.

## Duplicate Check

Before writing a section, verify it is not already present in the draft. Duplicates disqualify the letter and waste calls.
