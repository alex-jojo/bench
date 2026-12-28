# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the worksheet to satisfy the target deliverable of "Hand off the worksheet with the correct account dictionary attached for this batch."

## Possible Strategies
1. Confirm the worksheet lacks the "dictionary_attached" output (as per initial observations).
2. Use the `load_dictionary` tool to explicitly attach the account dictionary.
3. Verify the dictionary is correctly attached and no conflicting operations are applied.

## Retrieved Lessons
- The `load_dictionary` tool is explicitly required to attach the dictionary (dependency-r09-r19).
- The `dictionary_attached` output must be generated directly via `load_dictionary` (dependency-r09-r19).
- No other operations (e.g., `expand_account`, `map_lines`) can substitute for dictionary attachment (dependency-r09-r19).

## Execution Checklist
1. **Check current outputs**: Confirm "dictionary_attached" is missing (as per initial observation).
2. **Apply `load_dictionary`**: Execute the `load_dictionary` tool to attach the account dictionary.
3. **Verify output**: Ensure "dictionary_attached" is now present in available outputs.
4. **No conflicting operations**: Avoid applying `expand_account`, `map_lines`, or other tools that could invalidate the dictionary attachment.

## Cautions
- Do not reuse previously applied operations (e.g., `aggregate`, `expand_store`) that could conflict with dictionary attachment.
- Ensure the correct dictionary is used; no alternative methods (e.g., auto-attachment from `base_worksheet`) are valid.
- Publication is only valid if "dictionary_attached" is present and no other required outputs are missing.
- If "dictionary_attached" is already present, no action is needed (but this scenario assumes it is missing).

Current observations and environment feedback always override this skill.