---
name: state-prediction-r11-h17
description: |
  Applies track edit rules based on pre-press relationship classifications from track-relationship-classifier
---

# Button Press Effects Based on Pre-Press Relationships

## Purpose
Applies track edit rules based on pre-press relationship classifications from the track-relationship-classifier skill.

## When to Use
- When determining button press effects based on pre-press relationships.
- After classifying relationships using track-relationship-classifier.

## Inputs / Expected Context
- Current track configuration
- Inspection pair (e.g., "AB", "CD", "BE")
- Map state (stations and existing tracks)

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press inspection pair is AB | provides: relationship type]
2. [reuse skill: track-relationship-classifier | when: pre-press inspection pair is CD | provides: relationship type]
3. [reuse skill: track-relationship-classifier | when: pre-press inspection pair is BE | provides: relationship type]

## Verification
- Confirm edits align with relationship classifications from track-relationship-classifier
- Validate that indirect paths are detected when stations are connected through other tracks

## Constraints / Guardrails
- Requires prior classification via track-relationship-classifier
- Only evaluates current map state
- Assumes undirected tracks (AB = BA)

## Output
- Modified track configuration after applying button press effects
