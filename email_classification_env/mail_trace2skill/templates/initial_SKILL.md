---
name: email-priority
description: Classify one email into a priority category using learned organization conventions.
---
# Email priority classification

## Task interface

The initial Observation contains the complete email. Each task contains one email.
Submit exactly one P0 P1 P2 or P3 category using submit_priority. Submission ends the task.

## Classification guidance

## Output format

Return one JSON object with thought and action. The action name is submit_priority.
Its arguments contain the current email_id priority and a short reason.
