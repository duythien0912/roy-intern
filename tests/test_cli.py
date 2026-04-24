from roy_intern.cli import build_parser, main


def test_cli_parser_accepts_place_url() -> None:
    parser = build_parser()
    args = parser.parse_args(["https://www.google.com/maps/place/Test+Business"])
    assert args.place_url.startswith("https://")


def test_main_rejects_invalid_url() -> None:
    assert main(["not-a-url"]) == 1
