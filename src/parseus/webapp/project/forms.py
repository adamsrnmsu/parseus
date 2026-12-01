"""Forms accessible to the whole project."""

from urllib.parse import urlsplit

from django import forms
from django.core.exceptions import ValidationError


def validate_host_url(value):
    """An http(s) URL with a host. Unlike URLValidator, a single-label host such
    as a compose service name (http://elasticsearch:9200) is accepted."""
    try:
        parts = urlsplit(value)
        port_ok = parts.port is None or parts.port > 0
    except ValueError:  # a port that is not a number
        port_ok = False
    if not (port_ok and parts.scheme in ("http", "https") and parts.hostname) or " " in value:
        raise ValidationError("Enter a valid URL.", code="invalid")


class HostURLField(forms.URLField):
    """URLField that validates with validate_host_url."""

    default_validators = [validate_host_url]


class DataStoreForm(forms.Form):
    DATASTORE_CHOICES = (
        ("elasticsearch", "Elasticsearch"),
        ("opensearch", "OpenSearch"),
    )
    datastore_host = HostURLField(
        required=True, widget=forms.TextInput(attrs={"class": "form-control"})
    )
    datastore_type = forms.ChoiceField(
        choices=DATASTORE_CHOICES, widget=forms.Select(attrs={"class": "form-select"})
    )
    datastore_authenticate = forms.BooleanField(
        required=False,
        initial=False,
        label="Use Authentication",
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )
    datastore_username = forms.CharField(
        required=False,
        label="Datastore Username",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "username"}
        ),
    )
    datastore_password = forms.CharField(
        required=False,
        label="Datastore Password",
        widget=forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "password"}
        ),
    )
