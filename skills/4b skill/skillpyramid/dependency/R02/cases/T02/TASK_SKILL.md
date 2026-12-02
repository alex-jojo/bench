# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the supplier's account dictionary to the worksheet to meet the deliverable requirement of "Hand off the worksheet with the correct account dictionary attached".

## Possible Strategies
1. Check if the dictionary is already attached (via `inspect`).
2. If not, use `load_dictionary` to attach the dictionary.
3. Verify the dictionary is attached (via `inspect`).
4. Publish the worksheet once the dictionary is attached.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Group expansions and tool sequences are part of the broader workflow, but in this case, the critical step is directly attaching the dictionary.
- **dependency-r02-r18**: Explicitly attaching the dictionary is necessary for publication, as demonstrated by the failed publication in trajectories where `account_expanded` was missing.
- **dependency-r02-r10**: Validating the dictionary attachment through `inspect` ensures the required output (`dictionary_attached`) is present before publication.

## Execution Checklist
1. **Check current outputs**: Use `inspect` to verify if `dictionary_attached` is already present. If it is, skip to step 4.
2. **Apply `load_dictionary`**: Execute the `load_dictionary` tool to attach the supplier's account dictionary. This produces the `dictionary_attached` output.
3. **Verify attachment**: Use `inspect` again to confirm `dictionary_attached` is now present.
4. **Publish**: Use `publish` to submit the worksheet for the deliverable. Publication ends the order.

## Cautions
- **Avoid reapplying `load_dictionary`**: Once executed, reapplying this tool voids the candidate and ends the order.
- **Ensure dictionary compatibility**: Confirm the attached dictionary matches the batch requirements. If not, the publication will fail.
- **No unnecessary expansions**: Expanding groups like `expand_account` or `expand_period` is not required for this task, as the dictionary attachment is a direct action.

Current observations and environment feedback always override this skill.