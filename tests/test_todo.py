import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import todo  # noqa: E402


class TodoTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "tasks.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_load_missing_file(self):
        self.assertEqual(todo.load(self.path), [])

    def test_add_and_list(self):
        tasks = todo.load(self.path)
        first = todo.add_task(tasks, "写周报")
        second = todo.add_task(tasks, "读文档")
        todo.save(self.path, tasks)

        reloaded = todo.load(self.path)
        self.assertEqual([t["id"] for t in reloaded], [1, 2])
        self.assertEqual(reloaded[0]["text"], "写周报")
        self.assertFalse(reloaded[0]["done"])
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)

    def test_mark_done(self):
        tasks = [todo.add_task([], "买牛奶")]
        task = todo.find_task(tasks, 1)
        self.assertIsNotNone(task)
        task["done"] = True
        self.assertIn("[x]", todo.format_task(task))

    def test_find_missing_task(self):
        self.assertIsNone(todo.find_task([], 99))

    def test_cli_add_list_done_remove(self):
        args = ["--file", str(self.path)]
        self.assertEqual(todo.main(args + ["add", "写周报"]), 0)
        self.assertEqual(todo.main(args + ["list"]), 0)
        self.assertEqual(todo.main(args + ["done", "1"]), 0)
        self.assertEqual(todo.main(args + ["remove", "1"]), 0)
        self.assertEqual(todo.load(self.path), [])


if __name__ == "__main__":
    unittest.main()
