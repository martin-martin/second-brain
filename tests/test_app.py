from second_brain.app import main


def test_main_logs_greeting(capfd):
    main()
    captured = capfd.readouterr()
    assert "Hello from second_brain!" in captured.err


def test_log_format_is_compact(capfd):
    main()
    captured = capfd.readouterr()
    assert "| INF |" in captured.err
