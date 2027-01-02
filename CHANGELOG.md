# Changelog

## Unreleased

### Breaking changes
- `phoebus_dependencies` is replaced by `tools_java` and `tools_maven`,
  `phoebus_services_elasticsearch` by `service_elasticsearch`. All roles use the
  new ones. On existing hosts, follow the migration notes in
  `roles/tools_java/README.md` and `roles/service_elasticsearch/README.md` first.
- Variables are prefixed `phoebus_java_`, `phoebus_maven_` and `phoebus_elasticsearch_`.
- Maven is at `/opt/epics-tools/lib/maven`. JDKs stay at
  `/opt/epics-tools/lib/jvm/jdk-<version>`, but belong to root.
- The Elasticsearch service is called `elasticsearch`, runs under its own
  account on its own JDK, and has a default heap of 1 GB instead of 4 GB
  (`phoebus_elasticsearch_heap_size`).
- `phoebus_services_aa` gets its JDK 17 package from the `tools_java` role;
  `default_jdk_version` is gone.

### Added
- Basic roles for other roles to depend on: `tools_java`, `tools_maven` and
  `service_elasticsearch`. Each can install from a downloaded archive or with the
  system package manager (Rocky Linux 9, Fedora 44, Debian 13, Ubuntu 26.04),
  or leave the installation to others. Installation and configuration can run
  separately.
- `phoebus_services_kafka` installs the Java it needs.
- Molecule tests of the service roles on the new basic roles.

### Fixed
- `phoebus_services_mongodb`: no `storage.journal.enabled`, which MongoDB does not
  accept since 6.1.
- `phoebus_services_recceiver` uses Java 25, which the recceiver now needs.
- `phoebus_services_tomcat` failed on its first run, as it notified a handler
  that does not exist.

## 0.1.0
- Initialize ansible-phoebus repository.
- Add Ansible Galaxy collection scaffold for org.phoebus.
- Add placeholder roles for dependencies, tools, and services.
