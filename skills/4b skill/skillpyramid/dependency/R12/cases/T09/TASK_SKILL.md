# Source Posting Processor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to deliver original postings with period, store, source account, and signed amount details by expanding account, period, and store groups, mapping lines, and publishing the result.

## Possible Strategies
1. Expand account, period, and store groups to access required metadata.
2. Map lines to assign reporting lines to original postings.
3. Verify that the worksheet meets the deliverable criteria before publishing.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential processing of tools (expand_account, expand_period, expand_store) is required to generate required outputs.
- **dependency-r12-r08**: Expanding account, period, and store groups is essential to unlock the required output for publication.
- **dependency-r12-r03**: Expanding the period group is sufficient to enable publication, but other expansions may be necessary for full metadata resolution.

## Execution Checklist
1. **Expand account group** (`expand_account`) to access account-related metadata.
2. **Expand period group** (`expand_period`) to resolve period-related data.
3. **Expand store group** (`expand_store`) to access store-specific information.
4. **Map lines** (`map_lines`) to assign reporting lines to original postings.
5. **Publish** (`publish`) when the worksheet contains `source_rows` with period, store, source account, and signed amount details.

## Cautions
- Avoid reapplying operations already performed, as this voids the candidate.
- Ensure group expansions are applied before mapping to avoid missing prerequisites.
- Verify that all required outputs (`source_rows`, `period_expanded`, etc.) are present before publishing.
- Check that the worksheet meets the deliverable criteria (e.g., correct metadata, no missing prerequisites) before finalizing the publication.