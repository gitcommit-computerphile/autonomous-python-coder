#!/usr/bin/env python
import sys
import warnings

from assignment_coder.crew import AssignmentCoder

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

DEFAULT_ASSIGNMENT = (
    "Write a Python function that returns the first N Fibonacci numbers "
    "and print the first 100."
)


def run():
    assignment = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else DEFAULT_ASSIGNMENT

    print("\n" + "=" * 60)
    print("CODING ASSIGNMENT")
    print("=" * 60)
    print(assignment)
    print("=" * 60 + "\n")

    try:
        result = AssignmentCoder().crew().kickoff(inputs={"assignment": assignment})
        print("\n" + "=" * 60)
        print("RESULT")
        print("=" * 60)
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")