# Molecule tests for the tools_maven role

The scenarios run in a container with systemd (see `TESTING.md` in the
collection root) and share playbooks and tests. `default` tests
`phoebus_maven_install_method: archive`, `package` tests `package`. Both use a JDK from
the `tools_java` role.

After the idempotence check, `side_effect.yml` changes the configuration with the
method `none`.

| Test | Checks |
|---|---|
| `test_maven_runs_on_the_selected_jdk` | Maven 3.9 or newer runs on the JDK in `JAVA_HOME` |
| `test_install_method` | `maven` points to the unpacked release or the package |
| `test_maven_is_owned_by_root` | Maven belongs to root and nobody else can write to it |
| `test_login_shells_find_maven` | `mvn` is in `PATH` with `phoebus_maven_profile` |
| `test_downloads_through_the_configured_mirror` | Maven downloads through a mirror from `phoebus_maven_mirrors` |
| `test_configuration_without_installation` | the configuration changed with the method `none` is in effect |
