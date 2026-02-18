import pytest
from app.calculator.repl import CalculatorApp


def test_process_input_valid():
    app = CalculatorApp()
    result = app.process_input("add 2 3")
    assert result == 5


def test_process_input_invalid_format():
    app = CalculatorApp()
    with pytest.raises(ValueError):
        app.process_input("add 2")


def test_process_input_invalid_numbers():
    app = CalculatorApp()
    with pytest.raises(ValueError):
        app.process_input("add a b")


def test_process_input_divide_by_zero():
    app = CalculatorApp()
    with pytest.raises(ZeroDivisionError):
        app.process_input("divide 5 0")


def test_history_storage():
    app = CalculatorApp()
    app.process_input("add 1 1")
    assert len(app.history) == 1


def test_show_history_empty(capsys):
    app = CalculatorApp()
    app.show_history()
    captured = capsys.readouterr()
    assert "No calculations yet." in captured.out


def test_show_history_with_items(capsys):
    app = CalculatorApp()
    app.process_input("add 2 3")
    app.show_history()
    captured = capsys.readouterr()
    assert "add 2.0 3.0 = 5.0" in captured.out


def test_show_help(capsys):
    app = CalculatorApp()
    app.show_help()
    captured = capsys.readouterr()
    assert "add subtract multiply divide" in captured.out