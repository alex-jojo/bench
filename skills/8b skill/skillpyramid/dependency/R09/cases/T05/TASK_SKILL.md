# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts to produce the required mapped_rows output for financial reporting deliverables.

## Possible Strategies
1. Expand account group to enable mapping (using expand-group)
2. Load account dictionary for mapping reference (load_dictionary)
3. Map source postings to reporting lines (map_lines)
4. Verify completion before publishing

## Retrieved Lessons
- Use expand-group for account expansion when account_expanded is missing
- Load dictionary before mapping operations
- Map_lines requires both account_expanded and dictionary_attached
- Publish only when mapped_rows is confirmed

## Execution Checklist
1. **Confirm account_expanded availability**:  
   `inspect` to verify account_expanded is not already present

2. **Expand account group**:  
   Apply `expand_account` to generate account_expanded output

3. **Load account dictionary**:  
   Use `load_dictionary` to attach dictionary_attached output

4. **Map source postings**:  
   Execute `map_lines` to produce mapped_rows output

5. **Verify completion**:  
   `inspect` to confirm mapped_rows is available and matches requirements

6. **Publish deliverable**:  
   Use `publish` to submit worksheet with mapped_rows output

## Cautions
- Ensure account_expanded is available before mapping operations
- Verify dictionary_attachment is complete before mapping
- Monitor remaining work units (5 available) and calls (7 remaining)
- Do not skip expansion steps that are prerequisites for mapping
- Avoid applying operations already performed by the supplier

Current observations and environment feedback always override this skill.