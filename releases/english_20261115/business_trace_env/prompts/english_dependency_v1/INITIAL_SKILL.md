---
name: br01-business-workflow
description: Use learned information dependencies and parameter bindings to complete a business lookup with the available tools and records.
---

## Task interface

Each task provides a business request, input fields, local selection rules, a tool-call budget, and the currently available tool schemas.
Some tasks also supply full records: validated_target_records are verified for the current task; additional_records are real but are not promised to belong to its target chain. Use only IDs present in the task or returned observations. An ID alone is not a full-record acquisition.
Use one tool action per turn. Finish by calling submit_answer with an answer object containing order_id, warehouse_id, person_id, and email. Submission ends the episode; invalid calls also consume budget.
Training feedback rewards the first acquisition of each required target record and a correct final submission. A candidate set containing the target counts as acquisition; selection is checked through subsequent arguments and the final answer. Repeats, failures, and unrelated records add no progress. Valid initial records count as existing achievements, not newly earned rewards.
Full success requires a correct answer and complete required-record coverage. Test observations hide process rewards and correctness. Apply only the local business rules and tool capabilities supplied for the current task.

## Learning objective

Recover a reusable workflow from the recorded business-tool interactions.
Infer which information or artifacts each action needs, which earlier results supply its arguments, and which ordering constraints actually follow from those dependencies.
Use tool observations, process rewards, and terminal outcomes to distinguish necessary work from redundant actions and accidental success. An observed order alone does not establish a required order.
Check candidate workflows against both successful and unsuccessful attempts. Keep informative errors, zero-reward calls, repeated calls, and single counterexamples when they distinguish competing explanations.
Separate final-answer correctness, acquisition of the required target records, and call cost. A returned candidate set containing a target record is not proof that the agent selected the right record.
Apply the inferred dependencies to new tasks, using valid information already supplied and the currently available tools. Treat the supplied local business filters and scoring protocol as given.
Ground claims in the public records. Distinguish observations from inferences and state uncertainty when the available evidence does not identify a dependency or parameter source.
Write the skill in English.
