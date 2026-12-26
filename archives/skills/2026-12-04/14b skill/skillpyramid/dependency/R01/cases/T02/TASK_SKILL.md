# Worksheet Dictionary Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare a worksheet by attaching the required account dictionary for batch processing deliverables

## Possible Strategies
Directly attach the account dictionary using the load_dictionary tool since no prior processing steps are required for this specific deliverable. Verify the base worksheet is available and confirm the dictionary attachment before publication.

## Retrieved Lessons
- From dependency-r01-r04: Dictionary attachment workflow requires executing load_dictionary before publication to produce dictionary_attached
- From dependency-r01-r16: Dictionary attachment is a prerequisite for subsequent operations like mapping lines
- From hierarchical-worksheet-preparation: General worksheet processing requires respecting tool dependencies and output specificity

## Execution Checklist
1. Confirm base_worksheet is present in starting_stock
2. Execute load_dictionary to produce dictionary_attached
3. Use inspect to verify dictionary_attached is available in outputs
4. Execute publish when deliverable requirements are satisfied

## Cautions
- Ensure load_dictionary is executed before any mapping operations (if they were required)
- Verify work_units are sufficient for processing steps
- Confirm no conflicting operations have been performed on the worksheet
- If index_accounts is required as a prerequisite (per dependency-r01-r12), it must be executed before load_dictionary

Current observations and environment feedback always override this skill.