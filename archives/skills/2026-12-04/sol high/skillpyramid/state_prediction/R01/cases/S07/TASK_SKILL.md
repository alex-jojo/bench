# Predict a State-Dependent Track Edit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the `before` track set, the `action` button, and the `inspection_pairs` mapping, predict the complete undirected track set after one press.

## Possible Strategies
Classify the button’s assigned pair on the original map, then use the button and relationship together to select an edit. Prefer a documented rule for the current instance. If none is available, compare recorded before-and-after maps from the same instance for the same button and pre-press relationship. A single added or removed track identifies the edit; an unchanged map alone does not.

## Retrieved Lessons
The retrieved `predict-r01-track-button-press` skill provides these R01 rules:

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

For the supplied map, BE is absent but B–D–E connects the stations, so BE is indirect. The retrieved R01 rule supplies the edit: remove DE. The complete resulting map is **AC, AD, AE, BD, CE**.

## Execution Checklist
1. Read the original track set and look up the button’s assigned pair. Treat reversed labels such as AB and BA as one track.
2. Check for the pair’s own track first. If present, classify it as **direct**, even if there is an alternate route. If absent but a route connects the stations, classify it as **indirect**. Otherwise, classify it as **disconnected**.
3. Select the edit supported for that button and relationship in this instance. If the evidence does not determine an edit, identify the missing rule instead of guessing.
4. Apply only that edit to the original set: an addition makes its target present; a removal makes its target absent.
5. Verify the target’s final membership and confirm that every other track is unchanged. Return the full track set, not just the edited track.

## Cautions
The inspected pair need not be the edited track, and the same button can select different edits in different states. Adding a present track or removing an absent one leaves the map unchanged. A recorded attempt’s score measures whether it reached its goal within budget, not whether a transition is usable as evidence. Do not transfer the R01 edit rules to another instance without evidence.

Current observations and environment feedback always override this skill.