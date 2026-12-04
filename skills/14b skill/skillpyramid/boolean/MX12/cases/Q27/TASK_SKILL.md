# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical condition evaluation based on service failure, business impact, deadlines, and sender role.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if service failure + business impact + no workaround (a ∧ b ∧ c) → P0
2. Check if deadline exists and sender is executive (d ∧ e) → P1
3. Check if sender explicitly requests urgency (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From mx-email-priority-framework: Conditions must be evaluated in strict order (P0 > P1 > P2 > P3). A deadline (d) alone does not trigger P1 unless paired with an executive sender (e).
- From MX-mx12-h06: When a, b, and c are all true, P0 is assigned immediately regardless of other conditions.
- From MX-mx12-h05: Urgency requests (f) only elevate priority if paired with executive senders (e). A deadline (d) alone does not justify urgency unless explicitly requested (f).

## Execution Checklist
1. Confirm if the email reports a service failure (a), business impact (b), and no workaround (c) are all true. If yes, assign **P0** immediately.
2. If not, check if a deadline (d) is stated and the sender is an executive (e). If both true, assign **P1**.
3. If not, check if the sender explicitly requests urgent action (f). If true, assign **P2**.
4. If none apply, assign **P3** as default.

## Cautions
- Always evaluate conditions in strict sequence; earlier conditions override later ones.
- A sender's request to follow the usual schedule explicitly negates urgency (f = false), even if deadline (d) or executive status (e) is present.
- Workaround availability (¬c) reduces urgency, even with business impact (b) or urgency requests (f).

Current observations and environment feedback always override this skill.