<!--
Copyright (c) Ansible Project
GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
SPDX-License-Identifier: GPL-3.0-or-later
-->

# GitHub Action for settuping up nox

[![Linting](https://github.com/ansible-community/github-action-setup-nox/actions/workflows/nox.yml/badge.svg)](https://github.com/ansible-community/github-action-setup-nox/actions/workflows/nox.yml)
[![Testing](https://github.com/ansible-community/github-action-setup-nox/actions/workflows/test.yml/badge.svg)](https://github.com/ansible-community/github-action-setup-nox/actions/workflows/test.yml)
[![REUSE status](https://api.reuse.software/badge/github.com/ansible-community/github-action-setup-nox)](https://api.reuse.software/info/github.com/ansible-community/github-action-setup-nox)

A composite GitHub Action that set ups [nox](https://nox.thea.codes/).

This action is covered by the [Ansible Code of Conduct](https://docs.ansible.com/ansible/latest/community/code_of_conduct.html).

## Usage

To use the action, add the following step to your workflow file (for example `.github/workflows/nox.yml`) with the following steps in a job:

```yaml
- name: Check out your repository
  uses: actions/checkout@v7
  with:
    working-directory: my-code

- name: Install nox
  uses: ansible-community/github-action-setup-nox@v1
  with:
    python-versions: "3.11, 3.12, 3.13"

- name: Lint
  uses: ansible-community/github-action-run-nox@v1
  with:
    sessions: lint
    force-pythons: 3.11 3.12 3.13
    working-directory: my-code
```

## Versioning

The `main` branch contains the latest development version.
The `v1` branch contains a stable version that should not get breaking changes.
For the time being, `v1` is updated to the content of `main` after some testing.

## Options

The follow options can be provided to this GitHub Action.

<table>
  <tr>
    <th>Option</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>
      <code>python-versions</code>
      <br>
      (<b>required</b>)
    </td>
    <td>
      A comma-separated or newline separated list of Python versions to install.
      <br>
      Example: <code>3.13, 3.14, 3.15</code>.
    </td>
  </tr>
</table>

## License

This action is primarily licensed and distributed as a whole under the GNU General Public License v3.0 or later.

See [LICENSES/GPL-3.0-or-later.txt](https://github.com/ansible-community/github-action-build-collection/blob/main/COPYING) for the full text.

All files have a machine readable `SDPX-License-Identifier:` comment denoting its respective license(s) or an equivalent entry in an accompanying `.license` file. This conforms to the [REUSE specification](https://reuse.software/spec/).
