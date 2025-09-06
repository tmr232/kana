from kana.romkan import to_roma


def test_basic_romaji():
    assert to_roma("の") == "no"