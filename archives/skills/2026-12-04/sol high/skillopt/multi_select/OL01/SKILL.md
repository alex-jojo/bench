

### Resolve the required section set before writing
For each catalog ID, test always-required, never-required, and Boolean rules using at most two of the five attributes. Keep rules consistent with the historical labels and use any known omission constraints to rule out inconsistent combinations. Apply the surviving rules to the current flags and build the full required-ID checklist. If the rules disagree on a current decision, look for distinguishing evidence in the supplied material. A section's apparent purpose or the presence of reference values does not prove it applies, and a live append is not a policy test.

### Extract reliable labels from history
A successful draft gives the exact required section set for that work order. In any episode, reward 1 confirms inclusion. Reward 0 rules out inclusion only for an accepted first copy with exactly the catalog fields and the reference strings from that episode. Rejections, duplicates, wrong values, and unwritten sections in failed attempts do not establish exclusion. If a submitted letter failed even though every appended entry earned credit, at least one omitted section was required; do not assume which one. When comparing attempts on the same work order, check both section IDs and field values.

### Verify each payload before appending
Before calling `write_section`, confirm the ID is on the required checklist and absent from the latest draft. Use exactly that section's catalog field names and compare every outgoing string verbatim with the current work order, not with a historical draft. Use the returned draft as the record of what was appended: a rejection leaves it unchanged, and a second copy cannot repair an accepted wrong entry.

### Reconcile the full draft before submitting
Reserve one call for `submit`. Compare the latest returned draft with the full required-ID checklist and current reference: exactly one copy of each required section, no extras, and exact field names and values. Tool acceptance confirms the write was recorded, not that it was correct; even individually correct writes do not establish completeness.
