# phoebus_dependencies

Install the Java and Maven toolchain required by Phoebus roles.

## Variables

- `phoebus_dependencies_jdk_versions`: list of JDK versions and archive URLs to install
- `phoebus_dependencies_maven_version`: Maven version to install
- `phoebus_dependencies_maven_url`: Maven archive URL
- `phoebus_dependencies_account`: owner/group used for installed files
- `phoebus_dependencies_root`: installation root for shared dependencies
- `phoebus_dependencies_download_dir`: cache for the downloaded archives (default `${phoebus_dependencies_root}/.downloads`)

The account `phoebus_dependencies_account` must exist already.

## Updates and reinstalls

An archive is downloaded once into the download cache and unpacked only then,
so repeated runs change nothing. Changing a URL (e.g. to a newer JDK) downloads
and unpacks the new archive into the same `jdk-<version>` directory.
To force a reinstall, delete the archive from the download cache.

## Installed layout

- `${phoebus_dependencies_root}/jvm/jdk-<version>`
- `${phoebus_dependencies_root}/apache-maven-<version>`

## Tests

See `molecule/README.md`.
