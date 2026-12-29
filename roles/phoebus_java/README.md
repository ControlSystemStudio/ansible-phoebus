# phoebus_java

Install shared JDKs independently of Maven. Run with privilege escalation when
installing under `/opt`. The owner user and matching group must already exist;
the role does not create accounts or install system packages. Targets need Python,
GNU tar, gzip, CA certificates, and HTTPS access to the archive URLs.

## Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `phoebus_java_root` | `/opt/epics-tools/lib` | Shared installation root |
| `phoebus_java_account` | `csstudio` | Existing owner and group |
| `phoebus_java_jdk_versions` | JDK 21 and 25 | List of `version` and `url` mappings |

Each JDK is installed at `<root>/jvm/jdk-<version>`. Default archives target
Linux x86_64; supply matching archive URLs for other architectures.
The role does not change the system Java alternatives, `PATH`, or `JAVA_HOME`.
Consumers select a JDK using its full path.

```yaml
- name: Install Java
  hosts: all
  become: true
  roles:
    - role: org.phoebus.phoebus_java
```

For migration from `phoebus_dependencies`, rename
`phoebus_dependencies_root`, `phoebus_dependencies_account`, and
`phoebus_dependencies_jdk_versions` to their `phoebus_java_*` equivalents.
The archive versions and installed paths are unchanged.

## Tests

This role's `molecule/default` scenario tests both JDKs, including `java`
and `javac` versions, ownership, and repeat-run idempotence. See the collection
README for execution instructions.
