# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the `dictionary_attached` output is confirmed.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to meet the deliverable prerequisite.
2. Inspect the worksheet to verify `dictionary_attached` is available.
3. Publish the worksheet immediately after confirming the dictionary is attached.

## Retrieved Lessons
- **load-dictionary**: Ensures dictionary attachment is a prerequisite for subsequent operations like mapping or publication.
- **dependency-r12-r01**: Highlights dictionary attachment as a prerequisite for deliverables requiring `account_expanded` or other expansions.

## Execution Checklist
- **Step 1: Load Dictionary**  
  Call `load_dictionary` to attach the account dictionary.  
  *Input Check*: Base worksheet with `account_index` in `starting_stock`.  
  *Output Check*: Confirm `dictionary_attached` appears in `available_outputs` via `inspect`.

- **Step 2: Publish Worksheet**  
  Call `publish` immediately after verifying `dictionary_attached` is available.  
  *Constraint*: No further operations are needed since the deliverable is `dictionary_attached`.

## Cautions
- Ensure `load_dictionary` is called before attempting publication; skipping voids the candidate irreversibly.
- Verify `dictionary_attached` exists in `available_outputs` via `inspect` before proceeding to publication.
- No additional expansions (e.g., `expand_account`, `map_lines`) are required for this deliverable.

Current observations and environment feedback always override this skill.