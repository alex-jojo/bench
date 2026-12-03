---
name: pr01-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Determine which checks apply to the current five-attribute profile before using inspection findings to make the decision.

1. Use successful historical reports as exact applicability labels for their recorded profiles: listed checks apply and omitted checks do not. Also use the first valid inspection of each check on the correct historical application, even in a failed episode: reward 1 means applicable and reward 0 means inapplicable. A failed submission, invalid or repeated call, or uninspected check supplies no applicability label.
2. Evaluate A–F independently. For each check, retain all Boolean rules that fit its labels: always required, never required, or dependent on one or two of the five attributes. Apply a label directly to an identical profile; for a different profile, use the result only if all compatible rules agree. A partial profile match or a check's name is not enough to extend a label.
3. Classify each check as required, not required, or unresolved. If compatible rules disagree or none fit, recheck the labels and seek more labeled records or an authoritative policy reference. Do not resolve uncertainty using live inspection success, material quality, or the fact that a check was or was not inspected.

## Procedure

1. Use the current application ID to inspect every required check, even after finding a defect. Reserve one call for `submit_report` and keep each required check's returned `finding` and `evidence_id`.
2. Before submitting, reconcile `report.checks` with the required set. Resolve any outstanding applicability questions and fix any mismatch: each required `check_id` must appear exactly once with its exact `finding` and `evidence_id` from this episode, and no other check may appear. The list of inspected checks is not necessarily the required set.
3. Submit the report for the current application with `decision: request_changes` if any required finding is defective; otherwise use `decision: approve`.
