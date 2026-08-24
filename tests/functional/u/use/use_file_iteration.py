"""Tests for use-file-iteration."""
# pylint: disable=missing-function-docstring, unused-variable

# https://github.com/pylint-dev/pylint/issues/696


def basic_for_loop(f):
    for line in f.readlines():  # [use-file-iteration]
        print(line)


def basic_comprehension(f):
    return [line.strip() for line in f.readlines()]  # [use-file-iteration]


def direct_iteration_is_fine(f):
    for line in f:
        print(line)


def readlines_with_size_hint_is_fine(f):
    for line in f.readlines(2048):
        print(line)


def readlines_assigned_first_is_fine(f):
    lines = f.readlines()
    for line in lines:
        print(line)


def readlines_via_enumerate_is_fine(f):
    for i, line in enumerate(f.readlines()):
        print(i, line)
