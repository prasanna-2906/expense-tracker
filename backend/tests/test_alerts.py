from utils import alerts


def test_no_budget():
    assert alerts.budget_status(500, None) == alerts.NO_BUDGET


def test_under_threshold_is_ok():
    assert alerts.budget_status(79, 100) == alerts.OK


def test_warning_starts_at_80_percent():
    assert alerts.budget_status(80, 100) == alerts.WARNING
    assert alerts.budget_status(99.99, 100) == alerts.WARNING


def test_exceeded_at_100_percent():
    assert alerts.budget_status(100, 100) == alerts.EXCEEDED
    assert alerts.budget_status(150, 100) == alerts.EXCEEDED


def test_percent_used():
    assert alerts.percent_used(50, 200) == 25.0
    assert alerts.percent_used(50, None) is None
