"""Functional tests for the phoebus_dependencies role."""
import pytest

ROOT = "/opt/epics-tools/lib"
MAVEN = f"{ROOT}/apache-maven-3.9.9"


@pytest.mark.parametrize("version", ["21", "25"])
def test_jdk_runs(host, version):
    cmd = host.run(f"{ROOT}/jvm/jdk-{version}/bin/java -version")
    assert cmd.succeeded, cmd.stderr
    # 'java -version' prints to stderr, e.g. 'openjdk version "21.0.9"'
    assert f'version "{version}' in cmd.stderr


def test_maven_runs(host):
    cmd = host.run(
        f"JAVA_HOME={ROOT}/jvm/jdk-21 {MAVEN}/bin/mvn --version"
    )
    assert cmd.succeeded, cmd.stderr
    assert "Apache Maven 3.9.9" in cmd.stdout


@pytest.mark.parametrize("path", [f"{ROOT}/jvm/jdk-21", MAVEN])
def test_owned_by_service_account(host, path):
    assert host.file(path).user == "csstudio"
