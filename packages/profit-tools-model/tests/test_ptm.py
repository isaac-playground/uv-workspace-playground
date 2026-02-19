from profit_tools_model import message


def test_returns_custom_message():
    assert message() == "Hello from profit-tools-model!"
