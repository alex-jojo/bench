# Infer and Verify Gift-Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items the current order requires, then verify that the sealed box contains exactly one unit of each required item and nothing else.

## Possible Strategies
Use a successful historical box as an exact recipe only if all five order attributes match. Otherwise, infer the policy separately for each shelf ID. Test always, never, and every Boolean truth table over one or two attributes, including rules that depend on a false value. Reject rules that contradict reliable evidence. An item's inclusion is resolved if every surviving rule gives the same answer for the current profile, even if its general rule is not unique.

## Retrieved Lessons
The pooled historical evidence summarized in `evidence-guided-gift-box-packing` supports this store policy:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required exactly when `birthday` is true.
- `d` Tasting sample: required exactly when both `member` and `first_order` are true.
- `e` Decorative ribbon: required exactly when `gift_wrap` is true.
- `f` Extra cushioning pad: required exactly when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every shelf ID: present once means required; absent means not required. In any historical attempt, the first successful placement of an ID labels it: reward 1 means required, and reward 0 means not required. A duplicate, rejected action, or submission does not provide an item label. An item not placed in a failed attempt remains unlabeled by step rewards.

Compare final quantities by ID for attempts with identical attributes. If one succeeded, its quantities identify deficits and surpluses in the other. A failed sealed box rules out only that exact overall quantity match. If every placed item was required and there were no duplicates, at least one unplaced item was required; the failure does not say which one.

## Execution Checklist
1. Read all five attributes: birthday and gift wrapping are true only when marked Yes; member means store membership; first order means the customer's first purchase from this store; courier delivery is true and counter pickup is false. Check the live shelf, full box contents, and remaining calls.
2. Compute the target quantity for each shelf ID before placing anything. For the supplied profile—birthday, member, and first order true; gift wrapping and courier false—the target is one each of `a`, `b`, `c`, and `d`, and zero of every other ID. Recompute if the live profile differs.
3. Compare current and target quantities. An empty box for this profile needs four placements and one submission. Verify that the session is open before acting and keep at least one call in reserve for submission.
4. Add only a required unit that is still missing. After each attempt, check `ok`, the entire updated `box`, `calls_left`, and `status`. On rejection, read `error` and reconcile the box and budget before deciding whether to retry.
5. Submit only if the session is open, a call remains, and every quantity matches the target. Verify successful submission and `sealed` status; neither reveals the hidden grade.

## Cautions
Every successful placement adds a unit, and units cannot be removed. Count duplicates rather than comparing sets. Live rewards are hidden, and a successful placement does not establish that the item was needed. Do not use placements to probe uncertain rules. If the evidence conflicts or surviving rules disagree on the current profile, recheck the attributes, quantities, and reward labels before making an irreversible decision. Full placement credit can coexist with a failed final box.

Current observations and environment feedback always override this skill.