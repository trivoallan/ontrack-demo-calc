import pytest

from calc import main


@pytest.mark.parametrize(
    "argv, out",
    [
        (["add", "2", "3"], "5"),
        (["sub", "2", "3"], "-1"),
        (["add", "1.5", "2"], "3.5"),
        (["sub", "--", "-1", "2"], "-3"),
    ],
)
def test_ops(argv, out, capsys):
    main(argv)
    assert capsys.readouterr().out == out + "\n"


def test_rejects_non_number():
    with pytest.raises(SystemExit) as e:
        main(["add", "x", "2"])
    assert e.value.code == 2
