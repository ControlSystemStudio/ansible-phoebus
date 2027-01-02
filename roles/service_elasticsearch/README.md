# service_elasticsearch

Installs, configures and runs Elasticsearch 8 as the systemd service
`elasticsearch`, for the Phoebus services that need it.

Phoebus 6 uses the Elasticsearch 8 Java client, which does not support a 9.x
server.

## Installation methods

| | `archive` (default) | `package` |
|---|---|---|
| Source | release archive from elastic.co | Elastic's apt/dnf repository (the distributions have no package) |
| Version | `phoebus_elasticsearch_version` | newest 8.x at installation, or `phoebus_elasticsearch_package_version` |
| Release files | `<phoebus_elasticsearch_root>/release` | `/usr/share/elasticsearch` |
| Configuration | `<phoebus_elasticsearch_root>/config` | `/etc/elasticsearch` |
| Data | `<phoebus_elasticsearch_root>/data` | `/var/lib/elasticsearch` |
| Logs | `<phoebus_elasticsearch_root>/logs` | `/var/log/elasticsearch` |

With the third method, `none`, nothing is installed. Use it for hosts that get
Elasticsearch by other means, such as their image. The role checks that it finds
what the configuration relies on. The defaults match Elastic's packages:

| Variable | Default |
|---|---|
| `phoebus_elasticsearch_home` | `/usr/share/elasticsearch` |
| `phoebus_elasticsearch_conf_dir` | `/etc/elasticsearch`, with `jvm.options` and `log4j2.properties` |
| `phoebus_elasticsearch_data_dir` | `/var/lib/elasticsearch` |
| `phoebus_elasticsearch_logs_dir` | `/var/log/elasticsearch` |
| `phoebus_elasticsearch_account` | `elasticsearch` |
| `phoebus_elasticsearch_service` | `elasticsearch` |

`phoebus_elasticsearch_root` is `/opt/epics-tools/services/elasticsearch`. The data and
log directories can be changed with `phoebus_elasticsearch_data_dir` and
`phoebus_elasticsearch_logs_dir`.

With `archive`, a new version is unpacked next to the old one, then `release`
is switched to it and the service restarted. Old versions are not removed.

The role refuses to change the method on a host that already has an
installation, as that would start an empty Elasticsearch next to the existing
data.

## Usage

```yaml
- hosts: all
  roles:
    - role: org.phoebus.service_elasticsearch
      vars:
        phoebus_elasticsearch_heap_size: 4g
```

Java is not required: Elasticsearch comes with its own JDK. To use another
one, e.g. from the `tools_java` role, set `phoebus_elasticsearch_java_home`.

The three steps can be run separately with `tasks_from: install`, `configure`
and `service`. To prepare an image, use `phoebus_elasticsearch_manage_service: false`,
which installs and configures Elasticsearch without starting it.

## Security

- Elasticsearch listens on localhost only, without authentication or TLS.
  Before changing `phoebus_elasticsearch_network_host`, restrict access with a
  firewall or enable security: anyone who can reach it has full access.
- The `phoebus_elasticsearch_*_enabled` security variables only switch the features
  on. Set up passwords and certificates separately, with
  `phoebus_elasticsearch_extra_settings` for further settings.
- Release files and `elasticsearch.yml` belong to root and are read-only for the
  service.
- `archive`: the same goes for all configuration files except the keystore, and
  the systemd unit is sandboxed so that the service can only write to its data
  and log directories.
- `package`: the unit and the permissions of the other configuration files are
  Elastic's. The service account can write to some of them, e.g. `jvm.options`.

## Clusters

Run the role on every node, with `phoebus_elasticsearch_network_host` set to an address
the other nodes can reach:

```yaml
phoebus_elasticsearch_cluster_name: phoebus-es
phoebus_elasticsearch_discovery_type: ""
phoebus_elasticsearch_seed_hosts: ["10.0.1.11:9300", "10.0.1.12:9300", "10.0.1.13:9300"]
# Only until the cluster has formed
phoebus_elasticsearch_initial_master_nodes: [es1, es2, es3]
```

Clusters are not covered by the Molecule tests.

## Variables

All variables are described in `meta/argument_specs.yml`, defaults are in
`defaults/main.yml`.

## Requirements

- `archive`: `tar`, `gzip` and CA certificates on the target host
- `package` on Fedora: `python3-libdnf5`

## Migrating from phoebus_services_elasticsearch

Both roles use port 9200 and the same root directory, so they can't be used on
the same host. To migrate, stop and disable `phoebus_services_elasticsearch`,
remove its unit file and the `release` directory, change the owner of `data`
and `logs` recursively to `elasticsearch` (created by `tasks_from: install`),
then apply this role. Back up the data first; this migration is not tested.

## Tests

See `molecule/README.md`.
