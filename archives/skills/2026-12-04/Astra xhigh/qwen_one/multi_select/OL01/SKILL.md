# Write the onboarding letter

Select sections from the five work-order flags, then copy the listed fields verbatim from **this** work order's `reference`. A value may be present there even when its section does not belong in the letter.

| Section | Write one when | Exact fields | Evidence |
|---|---|---|---|
| `a` | Always | `position`, `start_date` | R08, R12 and R17 step 1 each earn 1. R03 step 5 earns 0 for a second copy. |
| `b` | Always | `contact_name`, `contact_email` | R08, R12 and R17 step 2 each earn 1. |
| `c` | `cohort_training` | `training_session`, `training_date` | R12 step 3 earns 1. R09 step 5 succeeds without it on the same flags except training. |
| `d` | `company_equipment` | `handover_method`, `handover_date` | R13 step 4 earns 1. R15 step 4 succeeds without it on the same flags except equipment. |
| `e` | Both `cross_city_move` and `support_requested` | `relocation_contact`, `relocation_deadline` | R10 step 3 earns 1 for both. R08 step 4 succeeds without it for a request alone, and R17 step 4 succeeds without it for a move alone. |
| `f` | `normally_remote` | `access_slot` | R07 step 5 and R11 step 5 earn 1 for remote employees. R09 step 5 and R14 step 4 succeed without it for on-site employees. |
| `x` | Never | `referral_code` | Correctly copied first writes earn 0 in R02 step 4 and R18 step 6. Successful drafts also exclude it. |
| `y` | Never | `benefit_name` | A correctly copied first write earns 0 in R05 step 4. Successful drafts across the other flag combinations also exclude it, including R08, R12 and R15. |

Use `write_section(section, fields)` in any order. Check keys and strings before each call. A valid write appends permanently, even with an incorrect value. R16 step 4 appended `f` with an `access_slot` different from the reference, earned 0, and the submission failed. Rewriting an appended section creates a duplicate. A rejected call leaves the draft unchanged and can be corrected.

Compare the entire draft against the target, including counts and every field. Call `submit()` with empty arguments when all required sections appear exactly once with the correct values. Reserve one of the 12 calls for submission. Live rewards are hidden. Across R01–R20 all applicability rules are unique within the stated two-attribute limit. A wrong value or a repeated write with reward 0 supplies no negative applicability label.
