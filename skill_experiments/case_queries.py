"""Describe public case evidence for skill retrieval."""


def email_text(email):
    role = email.get("from", {}).get("role")
    sender = f"Sender role: {role}\n" if role else ""
    return f"{sender}Subject: {email['subject']}\n\n{email['body']}"


def puzzle_text(board, button, tiles):
    tile = tiles[button]
    return f"Click glyph {tile['glyph']}; button {button} at row {tile['row']}, column {tile['column']}. Board before click: {board}."


def selection_query(prefix, case):
    if "profile" in case:
        profile = case["profile"]
    elif prefix == "PR":
        profile = case["initial_observation"]["application"]["profile"]
    elif prefix == "OL":
        profile = case["work_order"]["flags"]
    else:
        profile = case["order" if prefix == "GB" else "booking"]

    # Keyword matching loses the binding between a flag and its true/false value.
    # List active flags and the values of categorical attributes.
    facts = []
    for key, value in sorted(profile.items()):
        name = key.replace("_", " ")
        if value is True:
            facts.append(name)
        elif value is not False:
            facts.append(f"{name}: {value}")
    goal = {"GB": "Pack exactly one unit of each required shelf item for this order and seal the box",
            "PR": "Review the supplier application and submit a report",
            "MR": "Set up the meeting room", "OL": "Prepare the onboarding letter"}[prefix]
    query = goal + ". Current profile: " + (", ".join(facts) or "no active flags") + "."
    if prefix == "MR" and "on" in case:
        devices = [case["devices"][key] for key in sorted(case["on"])]
        query += " Devices already on: " + (", ".join(devices) or "none") + "."
    return query
