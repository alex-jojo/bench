"""English meeting-room work orders and public fact definitions."""


FACTS = """### Fact definitions

- presentation is true when a presentation is planned and false when none is planned.
- remote_attendees is true when anyone will join remotely and false when everyone will attend in person.
- training is true for a training session and false for a regular meeting with no training session.
- large_meeting is true when the organizer describes the group as large and false when they describe it as small.
- breakout_groups is true when attendees will split into smaller groups and false when they will stay together as one group."""


def fact_definitions(instance):
    if not instance.startswith("MR"):
        raise ValueError(f"Unknown venue: {instance}")
    return FACTS


def organizer_note(booking):
    size = "a large group" if booking["large_meeting"] else "a small group"
    attendance = "Some people will join remotely." if booking["remote_attendees"] else "Everyone will attend in person."
    event = "a training session" if booking["training"] else "a regular meeting with no training session"
    presentation = "We'll have a presentation" if booking["presentation"] else "We haven't planned a presentation"
    groups = "split into breakout groups" if booking["breakout_groups"] else "stay together as one group"
    return (f'From the organizer\n\n"We\'re {size}. {attendance} This is {event}. '
            f'{presentation}, and we\'ll {groups}."')


def table(headers, rows):
    lines = [headers, ["---"] * len(headers), *rows]
    return "\n".join("| " + " | ".join(line) + " |" for line in lines)


def room_task(case_id, initial):
    return "\n\n".join((
        f"# Room setup · Booking {case_id} at venue {initial['venue']}", organizer_note(initial["booking"]),
        "All devices are off. Select the devices required by this venue's policy.",
        table(("Device ID", "Device"), initial["devices"].items()),
        "Use enable_device for one device at a time. Each addition is permanent. "
        f"Call ready to confirm the final on-list. You have {initial['calls_left']} calls, including confirmation."))


def with_reference(body, kind, text):
    if not text or not text.strip():
        raise ValueError("Expected nonempty reference text")
    return f"{body}\n\n### Reference material ({kind})\n\n{text}"
