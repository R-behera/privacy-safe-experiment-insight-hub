from src.app.main import app


def test_title():
    assert app.title == 'Privacy-Safe Experiment Insight Hub'
