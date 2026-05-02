# python-template

This is a template for creating new Python projects. Projects will be configured
to use [uv] for project management, [ruff] for formatting and linting, [ty] for
type checking, [pytest] with [coverage] for testing, and [make] for task
orchestration.

Render the template into a new project in the current directory using
[cookiecutter] with:

```bash
uvx cookiecutter https://github.com/srstevenson/python-template.git
```

You will be prompted for a project name, project description, and author name.

[cookiecutter]: https://github.com/cookiecutter/cookiecutter
[coverage]: https://coverage.readthedocs.io/
[make]: https://www.gnu.org/software/make/
[pytest]: https://docs.pytest.org/
[ruff]: https://docs.astral.sh/ruff/
[ty]: https://docs.astral.sh/ty/
[uv]: https://docs.astral.sh/uv/
