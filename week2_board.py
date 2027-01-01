"""Offline issue-board exercises using fictional tickets. No API required."""

# Each ticket contains its ID, title, owner, status and days until due.
BOARD = [
    ("BIT-1", "Login error", " Ana ", "Doing", -2),
    ("BIT-2", "Add filters", "", "To do", 0),
    ("BIT-3", "Fix login", "Ana", "Done", -4),
    ("BIT-4", "Update form", "Ravi", "Doing", 3),
    ("BIT-5", "Test login", "ana", "To do", -1),
    ("BIT-6", "Fix search", "Ravi", "Done", 2),
]


def open_by_owner(board):
    """Group open work by owner, ignoring case and stray spaces."""
    groups = {}
    for key, title, owner, status, days in board:
        if status == "Done":
            continue
        name = owner.strip().title() or "Unassigned"
        groups.setdefault(name, []).append(key)
    return groups


def search_titles(board, query):
    """Search all ticket titles, ignoring case. Ignore an empty search."""
    query = query.strip().lower()
    if not query:
        return []
    return [row[0] for row in board if query in row[1].lower()]


def due_next(board):
    """Sort unfinished tickets by due date, breaking ties by ID."""
    active = [row for row in board if row[3] != "Done"]
    ordered = sorted(active, key=lambda row: (row[4], row[0]))
    return [row[0] for row in ordered]


def count_states(board):
    """Count tickets in each of the three supported states."""
    counts = {"To do": 0, "Doing": 0, "Done": 0}
    for row in board:
        counts[row[3]] += 1
    return counts


def move(board, key, target):
    """Return an updated copy. Reject unknown IDs or invalid transitions."""
    allowed = {"To do": ["Doing"], "Doing": ["Done", "To do"], "Done": ["Doing"]}
    updated = list(board)
    for index, row in enumerate(board):
        if row[0] == key:
            if target not in allowed[row[3]]:
                raise ValueError("Invalid transition")
            updated[index] = (key, row[1], row[2], target, row[4])
            return updated
    raise ValueError("Unknown ticket")


if __name__ == "__main__":
    print("Open work by owner")
    for name, keys in open_by_owner(BOARD).items():
        print(f"  {name:12} {', '.join(keys)}")
    print("Search login   ", ", ".join(search_titles(BOARD, "login")))
    print("Due order      ", ", ".join(due_next(BOARD)))
    print("Before move    ", count_states(BOARD))
    print("BIT-2 to Doing ", count_states(move(BOARD, "BIT-2", "Doing")))
