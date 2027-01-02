Role Name
=========

Install and configure Phoebus Web Runtime services.

Paths
-----

- Tomcat root: `/opt/epics-tools/services/tomcat`
- Tools root: `/opt/epics-tools/tools`
- pvws source: `/opt/epics-tools/tools/nsls2-pvws`
- dbwr source: `/opt/epics-tools/tools/nsls2-dbwr`

Defaults
--------

- pvws version: `nsls2_deploy`
- dbwr version: `nsls2_deploy`
- EPICS CA addr list: `localhost`
- EPICS CA max array bytes: `1000000`

Dependencies
------------

- `tools_java`
- `tools_maven`
- `org.phoebus:core-pv:4.6.10-SNAPSHOT` in the local Maven repository of the
  service account, as the `pvws` fork is built against it. It is not published,
  so the role fails on a host where that Phoebus version was not built before.
- `phoebus_services_tomcat`
