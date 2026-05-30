from ai_job_market_intelligence.cli import main


def test_main_runs_and_prints(capsys):
    main()
    captured = capsys.readouterr()
    assert "AI Job Market Intelligence" in captured.out
    assert "ready" in captured.out
