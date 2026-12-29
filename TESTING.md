# Testing

## Lint

`.github/workflows/lint.yml` runs `yamllint .` and `ansible-lint` on every
push and pull request. Run them locally from the collection root.

## Molecule

Roles with a `molecule/default` scenario are tested functionally with
[Molecule](https://ansible.readthedocs.io/projects/molecule/) and
[testinfra](https://testinfra.readthedocs.io/):

1. Molecule builds a container with systemd as PID 1 from the shared image
   definition `molecule/systemd/Dockerfile.j2`. The container is
   privileged and shares the host's cgroup namespace. Services really start,
   exactly as on a VM.
2. `prepare.yml` sets up anything the role expects to exist already, such
   as accounts and dependent services.
3. `converge.yml` applies the role under test.
4. Molecule's idempotence step applies the role again and fails if any task
   reports a change.
5. The testinfra tests in `molecule/default/tests/` check the result.
   Each role's `molecule/README.md` lists them.

`.github/workflows/molecule.yml` runs every scenario on Rocky Linux 9 and
Ubuntu 24.04. To add a role, give it a `molecule/default` scenario (copy an
existing one) and add it to the workflow's `role` matrix.

### Running locally

You need Docker, or Podman with its Docker-compatible socket (rootful,
because the systemd containers are privileged).

```bash
python3 -m venv ~/venvs/molecule
. ~/venvs/molecule/bin/activate
pip install -r requirements-test.txt

cd roles/<role>
molecule test

# Java and Maven scenarios:
MOLECULE_IMAGE=rockylinux/rockylinux:9 molecule test

# Systemd service scenarios:
MOLECULE_DISTRO=ubuntu:24.04 molecule test
```

While working on a role, `molecule converge` and `molecule verify` keep the
container. `molecule login` opens a shell in it, and `molecule destroy`
removes it.
