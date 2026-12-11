# phoebus_maven

Install Maven independently of Java. Run with privilege escalation when
installing under `/opt`. The owner user and matching group must already exist;
the role does not create accounts or install system packages. Targets need Python,
GNU tar, gzip, CA certificates, and HTTPS access to the archive URL.

## Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `phoebus_maven_root` | `/opt/epics-tools/lib` | Shared installation root |
| `phoebus_maven_account` | `csstudio` | Existing owner and group |
| `phoebus_maven_version` | `3.9.9` | Maven version |
| `phoebus_maven_url` | Apache archive URL derived from the version | Distribution archive |

Maven is installed at `<root>/apache-maven-<version>`. The role does not change
`PATH`, `JAVA_HOME`, or `MVN_HOME`, and has no implicit Java role dependency.
Running Maven requires Java; install `org.phoebus.phoebus_java` first or provide
an existing JDK.

```yaml
- name: Install the Phoebus toolchain
  hosts: all
  become: true
  roles:
    - role: org.phoebus.phoebus_java
    - role: org.phoebus.phoebus_maven
```

For migration from `phoebus_dependencies`, map
`phoebus_dependencies_root` to `phoebus_maven_root`,
`phoebus_dependencies_account` to `phoebus_maven_account`,
`phoebus_dependencies_maven_version` to `phoebus_maven_version`, and
`phoebus_dependencies_maven_url` to `phoebus_maven_url`.
The default version and installed path are unchanged.

## Tests

This role's `molecule/default` scenario checks Maven's version and Java
selection with each installed JDK, ownership, and repeat-run idempotence.
Java is installed during preparation, not as a dependency of the Maven role.
See the collection README for execution instructions.
