from typer.testing import CliRunner
from untitled_app.cli import app

runner = CliRunner()

def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "untitled-app version:" in result.stdout

def test_hello_default():
    result = runner.invoke(app, ["hello"])
    assert result.exit_code == 0
    assert "Hello, World!" in result.stdout

def test_hello_custom():
    result = runner.invoke(app, ["hello", "Ara"])
    assert result.exit_code == 0
    assert "Hello, Ara!" in result.stdout

def test_hello_uppercase():
    result = runner.invoke(app, ["hello", "Ara", "--uppercase"])
    assert result.exit_code == 0
    assert "HELLO, ARA!" in result.stdout
