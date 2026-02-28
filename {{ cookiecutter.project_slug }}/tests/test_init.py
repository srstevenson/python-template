from {{ cookiecutter.__module_name }} import hello


def test_hello() -> None:
    assert hello() == "Hello from {{ cookiecutter.project_slug }}!"
