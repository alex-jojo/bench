# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) according to organizational policy based on service failure, urgency, and sender role.

## Possible Strategies
1. Check for executive sender requesting urgency (e AND f) → P0
2. If no workaround available (c) → P0
3. If deadline stated (d) AND urgent request (f) → P1
4. If service failure (a) AND no business impact (¬b) AND no deadline (¬d) AND executive sender (e) → P2
5. Default to P3 if none apply

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when sender is executive (e) and explicitly requests urgent action (f)
- **MX-mx03-h04**: P0 when no workaround (c) or executive-urgent (e AND f)
- **MX-mx03-h07**: Executive urgency (e AND f) takes precedence over all other conditions
- **MX-mx03-h01**: Assign P1 for executive-led cases without urgent flags (e AND ¬a AND ¬b AND ¬c)
- **MX-mx03-h09**: Assign P2 for executive-led service failures without urgent requests (e AND a AND c AND ¬b AND ¬d AND ¬f)

## Execution Checklist
1. [Check e (executive sender) AND f (urgent request)] 
   - If true → Assign P0 immediately
2. If not, check c (no workaround available)
   - If true → Assign P0
3. If not, check d (deadline stated) AND f (urgent request)
   - If true → Assign P1
4. If not, check a (service failure) AND ¬b (no business impact) AND ¬d (no deadline) AND e (executive sender)
   - If true → Assign P2
5. If none apply → Assign P3 by default

## Cautions
- Executive urgency (e AND f) takes precedence over all other conditions
- A service failure (a) alone does not trigger P0 unless combined with e AND f or c
- No workaround (c) triggers P0 regardless of other factors
- Default to P3 only when no conditions match
- Always verify explicit mentions of urgency in the email body

Current observations and environment feedback always override this skill.