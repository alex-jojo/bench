

## Section Requirements Rule
Evaluate flags to determine required sections:
1. If cross_city_move is true and support_requested is true, include section e
2. If company_equipment is true, include section c
3. Always include sections a and b
4. Exclude sections not covered by the above conditions

## Validate Field Values
Ensure all field values match reference data exactly. Incorrect values (e.g., wrong dates, names) lead to task failure.

## Duplicate Prevention
Do not append sections already present in the draft. Duplicates result in zero credit and task failure.

## Final Validation
Before submitting, verify all required sections are present and no extra sections exist.

## Conditional Section Inclusion

Add these sections based on flag combinations:
- Include section c if cohort_training is true
- Include section e if cross_city_move or support_requested is true
- Include section f for access slot information

## Writing Order

Write sections in this sequence: a → b → conditional sections (c/e) → f. Submit only after all required sections are written with correct field values.
