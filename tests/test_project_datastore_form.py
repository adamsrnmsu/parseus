"""The settings modal's datastore form: which host URLs it accepts."""

import pytest

from parseus.webapp.project.forms import DataStoreForm


def host_errors(host):
    form = DataStoreForm({"datastore_host": host, "datastore_type": "elasticsearch"})
    form.is_valid()
    return form.errors.get("datastore_host")


@pytest.mark.parametrize(
    "host",
    [
        # a compose service name: the default host in parseus's own compose files
        "http://elasticsearch:9200",
        "http://localhost:9200",
        "https://es.example.com:9200",
        "http://10.0.0.5:9200",
    ],
)
def test_accepts_host(host):
    assert host_errors(host) is None


@pytest.mark.parametrize(
    "host",
    ["not a url", "ftp://elasticsearch:9200", "http://", "http://es:port", "http://a b:9200"],
)
def test_rejects_host(host):
    assert host_errors(host) == ["Enter a valid URL."]
