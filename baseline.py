"""Week 1: offline issue tracking with fictional ticket records."""


def priority(blocked, days_left):
    if blocked or days_left < 0:
        return "High"
    if days_left <= 2:
        return "Medium"
    return "Low"


def can_move(current, target):
    allowed = {"To do": ["Doing"], "Doing": ["Done", "To do"],
               "Done": ["Doing"]}
    return target in allowed.get(current, [])


def overdue(issues):
    result = []
    for key, state, days_left, owner in issues:
        if state != "Done" and days_left < 0:
            result.append(key)
    return result


def unassigned(issues):
    result = []
    for key, state, days_left, owner in issues:
        if state != "Done" and not owner.strip():
            result.append(key)
    return result


def completion(issues):
    if not issues:
        return 0.0
    done = 0
    for key, state, days_left, owner in issues:
        if state == "Done":
            done += 1
    return round(100 * done / len(issues), 2)


# Fields: issue key, status, days until due, owner.
board = [("BIT-1", "Doing", -1, "A"),
         ("BIT-2", "To do", 0, ""),
         ("BIT-3", "Done", -3, ""),
         ("BIT-4", "Doing", 4, "B")]
closed = [board[2]]
cases = [
    (priority, [(True, 5), (False, 2), (False, 3)], ["High", "Medium", "Low"]),
    (can_move, [("To do", "Done"), ("Doing", "Done"), ("Done", "Doing")],
     [False, True, True]),
    (overdue, [(board,), (closed,), ([],)], [["BIT-1"], [], []]),
    (unassigned, [(board,), (closed,), ([],)], [["BIT-2"], [], []]),
    (completion, [(board,), (closed,), ([],)], [25.0, 100.0, 0.0]),
]


def demo():
    print("Tickets on board        ", len(board))
    print("Blocked, due in 5 days  ", priority(True, 5))
    print("Move To do to Done?     ", can_move("To do", "Done"))
    print("Open and overdue        ", overdue(board))
    print("Open and unassigned     ", unassigned(board))
    print(f"Completed                {completion(board):.1f}%")


def run_checks(verbose=False):
    total = passed = 0
    for function, inputs, expected in cases:
        count = 0
        for args, answer in zip(inputs, expected):
            actual = function(*args)
            ok = actual == answer
            count += ok
            if verbose or not ok:
                print(f"{function.__name__}{args} -> {actual} (expected {answer})")
        print(f"{function.__name__:22} {count}/{len(inputs)} passed")
        total += len(inputs)
        passed += count
    print(f"Total                  {passed}/{total} passed")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        run_checks("--verbose" in sys.argv)
