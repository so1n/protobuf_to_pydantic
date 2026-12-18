from datetime import timedelta

import pytest
from pydantic import ValidationError, create_model

from protobuf_to_pydantic.constant import message_name_type_dict

DurationModel = create_model("DurationModel", duration=(message_name_type_dict["Duration"], ...))


@pytest.mark.parametrize(
    "value, expected",
    [
        ("P0DT0H0M22S", timedelta(seconds=22)),
        ("-PT1.5S", timedelta(seconds=-1.5)),
        ("22s", timedelta(seconds=22)),
        ("1.5", timedelta(seconds=1.5)),
    ],
)
def test_duration_strings(value: str, expected: timedelta) -> None:
    assert DurationModel(duration=value).duration == expected


def test_invalid_duration_string() -> None:
    with pytest.raises(ValidationError):
        DurationModel(duration="not a duration")
