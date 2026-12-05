import pytest

from app.netcheck import parse_ports


def test_parse_ports_basic():
    assert parse_ports("22, 80,443") == [22, 80, 443]


def test_parse_ports_ignores_blanks():
    assert parse_ports("22,,80, ") == [22, 80]


def test_parse_ports_rejects_out_of_range():
    with pytest.raises(ValueError):
        parse_ports("70000")
