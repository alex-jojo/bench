# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, and sender urgency.

## Possible Strategies
1. Check for executive urgency override (e AND f) → P0
2. Check for service failure + business impact + no workaround (a AND b AND c) → P0
3. Check for deadline with non-urgent request (d AND ¬(e AND f)) → P1
4. Default to P3 if none apply

## Retrieved Lessons
- Executive urgency (e AND f) takes precedence over all other conditions
- P0 is assigned when no workaround is available (c) or when executive urgency applies
- P1 is assigned when deadline (d) exists but executive urgency (e AND f) is not present

## Execution Checklist
1. Check if sender is executive (e) AND explicitly requests urgent action (f). If true, assign P0.
2. If not, check if all of these are true: service failure (a), business impact (b), and no workaround (c). If true, assign P0.
3. If not, check if deadline (d) is stated and executive urgency (e AND f) is false. If true, assign P1.
4. If none apply, assign P3.

## Cautions
- "Follow usual schedule" explicitly negates urgent request (f)
- Conditions must be evaluated in strict order
- Default to P3 only when no conditions match
- Verify all facts (a-f) are correctly identified from email content

Current observations and environment feedback always override this skill.