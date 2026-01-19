from my_python_tracker import main


def test_main_output(capfd):
    main()
    captured = capfd.readouterr()
    assert "Hello from my_python_tracker_v2!" in captured.out
