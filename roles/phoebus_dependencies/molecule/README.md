# Molecule tests for the phoebus_dependencies role

The `default` scenario installs the JDKs and Maven in a container with
systemd (see `TESTING.md` in the collection root), checks that the role is
idempotent, then runs the testinfra tests in `default/tests/`:

| Test | Checks |
|---|---|
| `test_jdk_runs` | every configured JDK runs and reports its version |
| `test_maven_runs` | Maven runs with the installed JDK |
| `test_owned_by_service_account` | the installation is owned by `phoebus_dependencies_account` |
