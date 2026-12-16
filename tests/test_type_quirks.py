import pytest
import yaml

from yaml.constructor import ConstructorError, SafeConstructor


def test_sexagesimal_int_place_limit() -> None:
    """ Validate base60 integer place limit behavior . """
    max_safe_b60_places = f'1:{"0:" * (SafeConstructor._max_base60_places - 2)}0'

    assert yaml.safe_load(max_safe_b60_places) == 60**999

    with pytest.raises(ConstructorError, match=f"(?s)sexagesimal int.+exceeded maximum.+{SafeConstructor._max_base60_places}.+places"):
        yaml.safe_load(max_safe_b60_places + ":1")


@pytest.mark.parametrize("loader_name", ("SafeLoader", "CSafeLoader", "FullLoader"))
def test_sexagesimal_int_place_limit_loaders(loader_name: str) -> None:
    """ Validate that an oversized base60 integer is rejected by every loader built on SafeConstructor. """
    loader = getattr(yaml, loader_name, None)
    if loader is None:
        pytest.skip(f"{loader_name} is not available")

    with pytest.raises(ConstructorError, match="(?s)sexagesimal int.+exceeded maximum"):
        yaml.load("value: 1" + ":59" * 100000, Loader=loader)
