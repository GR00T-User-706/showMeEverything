import unittest

from cli import config
from cli.output.filtering import filter_results
from cli.search.actions import action_names
from cli.search.arguments import parse_arguments


class SearchContractTests(unittest.TestCase):
    def setUp(self):
        self.original_regex = config.REGEX
        config.REGEX = True

    def tearDown(self):
        config.REGEX = self.original_regex

    def test_regex_alternation_is_or(self):
        rows = ["foo config", "bar settings", "baz config"]
        self.assertEqual(
            list(filter_results(rows, "foo|bar")),
            ["foo config", "bar settings"],
        )

    def test_include_patterns_are_anded_and_excludes_are_negative(self):
        rows = [
            "foo config",
            "bar settings",
            "foo backup",
            "baz config cache",
            "unrelated",
        ]
        self.assertEqual(
            list(filter_results(
                rows,
                "",
                include_patterns=("foo|bar", "config|settings"),
                exclude_patterns=("backup|cache",),
            )),
            ["foo config", "bar settings"],
        )

    def test_empty_pattern_returns_full_dump(self):
        rows = ["one", "two", "three"]
        self.assertEqual(list(filter_results(rows, "")), rows)

    def test_empty_include_and_exclude_patterns_are_noops(self):
        rows = ["one", "two"]
        self.assertEqual(
            list(filter_results(rows, "", ("",), ("",))),
            rows,
        )

    def test_glob_mode_treats_pipe_literally(self):
        config.REGEX = False
        rows = ["foo", "bar", "foo|bar"]
        self.assertEqual(
            list(filter_results(rows, "foo|bar")),
            ["foo|bar"],
        )

    def test_include_and_exclude_arguments_are_required(self):
        args, unknown, errors = parse_arguments(["--include"])
        self.assertIn("--include requires a pattern argument", errors)
        self.assertEqual(args.include_patterns, [])
        self.assertEqual(unknown, [])

        args, unknown, errors = parse_arguments(["--exclude"])
        self.assertIn("--exclude requires a pattern argument", errors)
        self.assertEqual(args.exclude_patterns, [])
        self.assertEqual(unknown, [])

    def test_custom_path_remains_a_required_argument(self):
        args, unknown, errors = parse_arguments(["--custom-path", "/tmp"])
        self.assertEqual(args.custom_path, "/tmp")
        self.assertEqual(errors, [])

        _, _, errors = parse_arguments(["--custom-path"])
        self.assertIn("--custom-path requires a directory path argument", errors)

    def test_manager_selector_alone_defaults_to_repository_search(self):
        self.assertEqual(action_names(["--apt"]), ["packages"])
        self.assertEqual(action_names(["--pacman"]), ["packages"])

    def test_global_package_operations_remain_available(self):
        self.assertEqual(action_names(["--apt", "--installed"]), ["installed"])
        self.assertEqual(action_names(["--pkg"]), ["packages"])
        self.assertEqual(action_names(["--not-installed"]), ["not_installed"])
        self.assertEqual(action_names(["--files"]), ["files"])

    def test_manager_specific_operations_dispatch_directly(self):
        self.assertEqual(action_names(["--apt-installed"]), ["apt_installed"])
        self.assertEqual(action_names(["--pacman-not-installed"]), ["pacman_not_installed"])
        self.assertEqual(action_names(["--dnf-files"]), ["dnf_files"])
        self.assertEqual(action_names(["--zypper-installed"]), ["zypper_installed"])
        self.assertEqual(action_names(["--apk-files"]), ["apk_files"])

    def test_pkg_full_runs_all_four_operations_and_honors_selector(self):
        self.assertEqual(
            action_names(["--pkg-full", "--apt"]),
            ["packages", "installed", "not_installed", "files"],
        )


if __name__ == "__main__":
    unittest.main()
