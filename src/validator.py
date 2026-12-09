
from calculator import Calculator


def validate_program(puzzle, program):
    """
    Independently checks whether a program solves a puzzle.
    Returns a report rather than silently accepting errors.
    """

    try:
        calc = Calculator(
            starting_values=puzzle["starting_values"],
            value_limit=puzzle["value_limit"],
            register_count=puzzle["registers"],
        )

        calc.execute_program(program)

        targets = set(puzzle["targets"])
        missing = targets - calc.generated

        return {
            "valid": len(missing) == 0,
            "instructions": len(program),
            "missing_targets": sorted(missing),
            "error": None,
        }

    except Exception as exc:  # noqa: BLE001
        return {
            "valid": False,
            "instructions": len(program),
            "missing_targets": [],
            "error": str(exc),
        }
