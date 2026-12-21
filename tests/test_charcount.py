from tools.charcount import check, count_chars


def test_count_chars_ignores_newlines():
    assert count_chars("あい\nうえ\r\nお") == 5


def test_count_chars_counts_spaces():
    assert count_chars("あ い　う") == 5


def test_check_range():
    assert check("あ" * 360, 400).ok
    assert check("あ" * 400, 400).ok
    assert check("あ" * 359, 400).too_short
    assert check("あ" * 401, 400).too_long
