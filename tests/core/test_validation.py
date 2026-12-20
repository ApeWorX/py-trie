import pytest

from trie.exceptions import ValidationError
from trie.validation import validate_is_bin_node


def test_validate_is_bin_node_rejects_empty_bytes():
    with pytest.raises(ValidationError):
        validate_is_bin_node(b"")
