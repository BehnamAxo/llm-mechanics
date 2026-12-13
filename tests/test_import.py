"""Smoke test for the installed package."""

from importlib import import_module


def test_package_import() -> None:
    package = import_module("llm_mechanics")

    assert package.__name__ == "llm_mechanics"
