# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate check applicability using attribute combinations, inspect required checks, and submit findings based on policy rules for supplier applications.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather evidence
3. Compile findings into a compliant report
4. Submit report with decision based on findings

## Retrieved Lessons
- **Check A (Entity identity)**: Always required (no attribute dependency)
- **Check B (Account ownership)**: Required when supplier_tier is premium
- **Check C (Direct settlement documents)**: Required when settlement_channel is direct
- **Check E (Data processing terms)**: Required when data_access is not none
- **Check F (Onsite staff credentials)**: Required when onsite_service is true

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Always required
2. **Inspect Check B** (Account ownership) - Required for premium tier
3. **Inspect Check C** (Direct settlement documents) - Required for direct channel
4. **Inspect Check E** (Data processing terms) - Required for anonymous data access
5. **Submit Report** with findings and evidence IDs

## Cautions
- Ensure checks are evaluated based on exactly two attributes
- Avoid inspecting non-applicable checks (e.g., platform authorization for direct channel)
- Handle defective materials by requesting changes if any applicable check has a defective finding

Current observations and environment feedback always override this skill.