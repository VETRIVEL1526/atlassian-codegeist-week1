"""Run the twenty board checks with python3 week2_tests.py."""
import week2_board as solve

board = solve.BOARD
closed = [board[2], board[5]]
one = [("T1", "Edit title", " ", "To do", 0)]
tied = [("T2", "Review", "B", "Doing", 0), one[0]]
expected_groups = {"Ana": ["BIT-1", "BIT-5"], "Unassigned": ["BIT-2"], "Ravi": ["BIT-4"]}

tests = [
    (solve.open_by_owner, [
        ((board,), expected_groups), ((closed,), {}),
        (([],), {}), ((one,), {"Unassigned": ["T1"]})]),
    (solve.search_titles, [
        ((board, " LoGiN "), ["BIT-1", "BIT-3", "BIT-5"]),
        ((board, "none"), []), ((board, ""), []), (([], "a"), [])]),
    (solve.due_next, [
        ((board,), ["BIT-1", "BIT-5", "BIT-2", "BIT-4"]), ((closed,), []),
        ((tied,), ["T1", "T2"]), (([],), [])]),
    (solve.count_states, [
        ((board,), {"To do": 2, "Doing": 2, "Done": 2}),
        (([],), {"To do": 0, "Doing": 0, "Done": 0}),
        ((closed,), {"To do": 0, "Doing": 0, "Done": 2}),
        ((one,), {"To do": 1, "Doing": 0, "Done": 0})]),
    (solve.move, [
        ((one, "T1", "Doing"), [("T1", "Edit title", " ", "Doing", 0)]),
        ((one, "T1", "Done"), "Invalid transition"),
        ((one, "T9", "Doing"), "Unknown ticket"),
        (([board[2]], "BIT-3", "Doing"), [("BIT-3", "Fix login", "Ana", "Doing", -4)])]),
]


def run(verbose=False):
    from copy import deepcopy
    total = passed = 0
    for function, cases in tests:
        wins = 0
        for args, expected in cases:
            before = deepcopy(args)
            try:
                actual = function(*args)
            except ValueError as error:
                actual = str(error)
            ok = actual == expected and args == before
            wins += int(ok)
            if verbose or not ok:
                print(function.__name__, before)
                print("Expected:", expected)
                print("Actual:  ", actual)
                print("Input unchanged:", args == before, "|", "PASS" if ok else "FAIL")
        print(f"{function.__name__:22} {wins}/{len(cases)} passed")
        passed += wins
        total += len(cases)
    print(f"Total                  {passed}/{total} passed")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    run("--verbose" in sys.argv)
