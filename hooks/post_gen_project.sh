#!/usr/bin/env bash

set -euo pipefail

jj git init
uv add --dev coverage pytest ruff ty
just fmt lint test
