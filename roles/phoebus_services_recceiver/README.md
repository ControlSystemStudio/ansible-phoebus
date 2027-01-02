# phoebus_services_recceiver

Install and run the ChannelFinder Recceiver service from https://github.com/ChannelFinder/recceiver.

## Files

- Service root: `/opt/epics-tools/services/recceiver`
- Jar: `/opt/epics-tools/services/recceiver/recceiver.jar`
- Config: `/opt/epics-tools/services/recceiver/application.properties`
- Systemd unit: `/etc/systemd/system/phoebus_services_recceiver.service`

## Defaults

- Java: `/opt/epics-tools/lib/jvm/jdk-25`
- Maven: `/opt/epics-tools/lib/maven`
- TCP bind: `0.0.0.0`
- TCP port: `5064`
- UDP broadcast port: `5049`
- ChannelFinder service URL: `http://localhost:9090/ChannelFinder`

## Dependencies

- `tools_java`
- `tools_maven`
- `phoebus_services_cf` has to be applied first, on the same host: the systemd
  unit requires its service. It is not installed automatically.
