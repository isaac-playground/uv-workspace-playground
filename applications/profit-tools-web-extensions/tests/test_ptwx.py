
def test_returns_custom_message():
    from profit_tools_web_extensions import message

    assert message() == "Hello from profit-tools-web-extensions!"