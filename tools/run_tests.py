"""一括検証コマンド。unittest discover は0件でも成功扱いになるため、
テストが0件、または全件skipの場合も失敗（exit 1）にする。"""
import sys
import unittest


def main() -> int:
    suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        return 1
    if result.testsRun == 0:
        print("FAIL: no tests were run", file=sys.stderr)
        return 1
    if len(result.skipped) == result.testsRun:
        print("FAIL: all tests were skipped", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
