import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Deployment(unittest.TestCase):
    def test_update_delegates_to_fixed_guarded_command(self):
        text = (ROOT / "update.sh").read_text()
        self.assertIn("exec /usr/local/sbin/nas-app-update ampersight", text)
        self.assertNotIn("compose", text.lower().replace("plain compose update", ""))
        self.assertNotIn("--bootstrap", text)

    def test_backup_delegates_to_sealed_central_profile(self):
        text = (ROOT / "scripts/backup-db.sh").read_text()
        self.assertIn("/usr/local/libexec/ampersight-updater/ampersight-backup.py", text)
        self.assertNotIn("compose", text)

    def test_central_profile_has_no_local_database(self):
        text = (ROOT / "deploy/synology/compose.central.yaml").read_text()
        self.assertNotIn("  db:", text)
        self.assertNotIn("depends_on", text)
        self.assertIn("PGUSER: ampersight_app", text)
        self.assertIn("PGHOST: nas-postgres", text)
        self.assertIn("name: nas_pg_ampersight", text)
        self.assertIn("./data:/data:ro", text)


class PublishedImage(unittest.TestCase):
    def test_compose_defaults_to_the_ampersight_image(self):
        text = (ROOT / "docker-compose.yml").read_text()
        self.assertIn(
            "image: ${ELECTRIC_IMAGE:-ghcr.io/wjdecorte/ampersight:latest}",
            text,
        )
        self.assertNotIn("ghcr.io/wjdecorte/electric-dashboard", text)

    def test_env_example_uses_the_ampersight_image(self):
        text = (ROOT / ".env.example").read_text()
        self.assertIn("ELECTRIC_IMAGE=ghcr.io/wjdecorte/ampersight:latest", text)
        self.assertIn(
            "# ELECTRIC_IMAGE=ghcr.io/wjdecorte/ampersight:sha-FULL_COMMIT_SHA",
            text,
        )
        self.assertNotIn("ghcr.io/wjdecorte/electric-dashboard", text)

    def test_readme_documents_the_ampersight_image(self):
        text = (ROOT / "README.md").read_text()
        self.assertIn("ghcr.io/wjdecorte/ampersight", text)
        self.assertNotIn("ghcr.io/wjdecorte/electric-dashboard", text)


if __name__ == "__main__":
    unittest.main()
