

## Mandatory Sections
Always include sections a and b in every onboarding letter. These sections contain essential employee information that is always required.

## Conditional Sections
Include section c when cohort_training is true. Include section e when support_requested is true. Include section f when cross_city_move or normally_remote is true. These conditions align with the policy's requirement to evaluate sections based on up to two attributes.

## Rule: Field Value Verification
For each required section, copy fields exactly from the reference data. Validate that all field values match the work_order before writing.

## Rule: Duplicate Prevention
Track written sections to avoid duplicates. If a section is already in the draft, skip writing it again.
