def categorize(note):
    note = note.lower()

    if "study" in note:
        return "Education"
    elif "buy" in note:
        return "Shopping"
    elif "meeting" in note:
        return "Work"
    return "General"