import unittest
from dubbing import Job, Status


class DubbingTests(unittest.TestCase):
    def test_publish_requires_approval(self):
        job = Job("demo")
        self.assertFalse(job.can_publish())
        job.advance(Status.TRANSCRIBED, value="hello")
        job.advance(Status.TRANSLATED, value="salom")
        job.advance(Status.PREVIEW_READY, value="preview.mp4")
        job.advance(Status.APPROVED, value="reviewed")
        self.assertTrue(job.can_publish())

    def test_state_cannot_move_backwards(self):
        job = Job("demo", Status.TRANSLATED)
        with self.assertRaises(ValueError):
            job.advance(Status.TRANSCRIBED, value="old")


if __name__ == "__main__":
    unittest.main()
