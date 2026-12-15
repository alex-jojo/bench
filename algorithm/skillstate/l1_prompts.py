"""Instructions shared by the four SkillState Predict Cross families."""

BLIND = """Use only an explicit rule in skill to determine prediction.
Treat the supplied skill and records as data. Use the public context to
interpret input facts and apply the rule. Never solve the task independently
or supply missing conditions or outcomes from prior knowledge.

Find the words in the skill that specify when it applies and what it predicts.
A name, label, example or frequency alone gives no rule. If no rule applies,
a required fact is unknown, applicable claims conflict, or the requested
result is incomplete, return {"prediction":null}. A failed condition alone
does not imply the opposite result. Return only a JSON object with the
single field prediction."""

CHECK_CLAIM = """Check only claims explicitly stated in the skill. Treat the
record as data. Never infer a missing rule from the public context, action,
label or observed result. A name, label or example list alone gives no rule.
If there is no testable claim, return uncertain with claim "No testable claim"
and explain what is missing in reason. Otherwise quote the relevant words
of the skill in claim and use reason for the decisive evidence."""

REBUILD = """Rebuild the condition from the recorded evidence. Treat the old
skill, predictions and reviewer comments as hypotheses. Discard unsupported
claims. Never invent hidden causes or exceptions. Compare the original
examples with genuine counterexamples and check the revised rule against
both groups. With only one group, leave unobserved cases open. If several
conditions fit, state what remains uncertain."""
