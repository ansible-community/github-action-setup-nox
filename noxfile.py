# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or
# https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2026 Felix Fontein <felix@fontein.de>

from __future__ import annotations

import re
from pathlib import Path

import nox


@nox.session(allow_parallel=True, requires=["yamllint", "reuse", "zizmor"], default=True)
def lint(session: nox.Session):
    pass


@nox.session(allow_parallel=True)
def yamllint(session: nox.Session) -> None:
    session.install("-r", "requirements/yamllint.txt")
    session.run("yamllint", ".")


@nox.session(allow_parallel=True)
def reuse(session: nox.Session) -> None:
    session.install("-r", "requirements/reuse.txt")
    session.run("reuse", "lint")


@nox.session(allow_parallel=True)
def zizmor(session: nox.Session) -> None:
    session.install("-r", "requirements/zizmor.txt")
    session.run("zizmor", ".")


requirements_files = sorted(p.stem for p in Path("requirements").glob("*.in"))


@nox.session(name="pip-compile")
@nox.parametrize(["req"], requirements_files, requirements_files)
def pip_compile(session: nox.Session, req: str) -> None:
    session.install("-r", "requirements/pip-compile.txt")
    python_version = "3.10"

    in_file = f"requirements/{req}.in"
    out_file = f"requirements/{req}.txt"
    check_mode = "--check" in session.posargs

    args = []
    if not check_mode:
        args.append("--upgrade")
    session.run(
        "uv",
        "pip",
        "compile",
        "--universal",
        "--quiet",
        "--python-version",
        python_version,
        "--output-file",
        out_file,
        *args,
        in_file,
    )

    if check_mode:
        check_no_modifications(
            session,
            where=[out_file],
            message=f"Output file {out_file} was changed!",
            show_diff=True,
        )
