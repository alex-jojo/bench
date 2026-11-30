"""Explicit policy for the historical supplier-review adapter."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

POLICY = (
    "This environment integration run provides the complete rules explicitly and does not evaluate learning from experience.\n"
    "A (entity identity) and B (account ownership) apply to all applications.\n"
    "C (direct settlement documents) applies only to overseas applicants using direct settlement.\n"
    "D (platform payment authorization) applies only to overseas applicants using a platform.\n"
    "E (data processing terms) applies only when identifiable personal data is accessed. Anonymous aggregate data does not require it.\n"
    "F (onsite staff credentials) applies only when providing onsite services.\n"
    "X (document formatting) and Y (promotional materials) are outside the admission requirements.\n"
    "Complete all applicable checks. List only those checks and report the findings and evidence observed in this episode. "
    "If all applicable materials pass, submit approve. Otherwise submit request_changes. Complete the remaining applicable checks even after finding a defect."
)
