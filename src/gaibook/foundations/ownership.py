"""Request data consists of mutable lists of immutable strings."""
type Tags = dict[str, list[str]]


def build_request(tags: Tags | None = None) -> Tags:
    """Own the mapping and each list. Sharing immutable strings is safe."""
    if tags is None:
        return {"topics": []}
    return {key: values.copy() for key, values in tags.items()}
