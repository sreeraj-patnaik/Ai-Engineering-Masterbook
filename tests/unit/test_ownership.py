from copy import deepcopy

import pytest

from gaibook.foundations.ownership import build_request


def test_defaults_are_independent():
    one, two = build_request(), build_request()
    assert one == two and one is not two
    one["topics"].append("first")
    assert two["topics"] == []
    assert build_request({}) == {}


def test_copy_boundary():
    source = {"topics": ["a"], "tags": ["b"]}
    alias, shallow, deep = source, source.copy(), deepcopy(source)
    result = build_request(source)
    assert alias is source and shallow is not source
    assert shallow["topics"] is source["topics"]
    assert result == deep == source
    for key in source:
        assert result[key] is not source[key]
    source["topics"].append("c")
    result["tags"].append("d")
    assert deep == {"topics": ["a"], "tags": ["b"]}
    assert result["topics"] == ["a"] and source["tags"] == ["b"]


@pytest.mark.parametrize("reverse", [True, False])
def test_teaching_counterexample(reverse):
    def faulty(tags={"topics": []}):
        return tags

    def isolated(factory):
        factory()["topics"].append("x")
        return factory()["topics"] == []

    pairs = [(faulty, False), (build_request, True)]
    for factory, expected in pairs[:: -1 if reverse else 1]:
        assert isolated(factory) is expected
