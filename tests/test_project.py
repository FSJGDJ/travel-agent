import ast
from pathlib import Path
import unittest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
AGENT_FILE = PROJECT_ROOT / "agent.py"


class TestProject(unittest.TestCase):
    def test_agent_has_valid_python_syntax(self):
        source = AGENT_FILE.read_text(encoding="utf-8")
        ast.parse(source, filename=str(AGENT_FILE))

    def test_agent_reads_keys_from_environment(self):
        source = AGENT_FILE.read_text(encoding="utf-8")
        self.assertIn('os.environ.get("DEEPSEEK_API_KEY"', source)
        self.assertIn('os.environ.get("TAVILY_API_KEY"', source)

    def test_repository_support_files_exist(self):
        expected = [
            ".env.example",
            ".gitignore",
            "LICENSE",
            "README.md",
            "requirements.txt",
        ]
        for relative_path in expected:
            with self.subTest(path=relative_path):
                self.assertTrue((PROJECT_ROOT / relative_path).is_file())


if __name__ == "__main__":
    unittest.main()
