from types import SimpleNamespace
from typing import TYPE_CHECKING, cast

import pytest
from strawberry_sqlalchemy_mapper import (
    MissingSQLAlchemyLoaderError,
    StrawberrySQLAlchemyLoader,
)
from strawberry_sqlalchemy_mapper.mapper import _get_loader_from_info

if TYPE_CHECKING:
    from strawberry.types import Info


def _info(context):
    return cast("Info", SimpleNamespace(context=context))


def test_missing_loader_dict_context():
    with pytest.raises(MissingSQLAlchemyLoaderError, match="sqlalchemy_loader"):
        _get_loader_from_info(_info({}))


def test_missing_loader_none_context():
    with pytest.raises(MissingSQLAlchemyLoaderError, match="sqlalchemy_loader"):
        _get_loader_from_info(_info(None))


def test_missing_loader_object_context_without_attribute():
    with pytest.raises(MissingSQLAlchemyLoaderError, match="sqlalchemy_loader"):
        _get_loader_from_info(_info(SimpleNamespace()))


def test_missing_loader_none_value():
    with pytest.raises(MissingSQLAlchemyLoaderError, match="sqlalchemy_loader"):
        _get_loader_from_info(_info({"sqlalchemy_loader": None}))


def test_loader_returned_from_dict_context():
    loader = StrawberrySQLAlchemyLoader(bind=None)
    assert _get_loader_from_info(_info({"sqlalchemy_loader": loader})) is loader


def test_loader_returned_from_object_context():
    loader = StrawberrySQLAlchemyLoader(bind=None)
    context = SimpleNamespace(sqlalchemy_loader=loader)
    assert _get_loader_from_info(_info(context)) is loader
