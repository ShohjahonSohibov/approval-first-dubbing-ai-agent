"""Provider-neutral approval state machine for a dubbing job."""

from dataclasses import dataclass
from enum import StrEnum


class Status(StrEnum):
    QUEUED = "queued"
    TRANSCRIBED = "transcribed"
    TRANSLATED = "translated"
    PREVIEW_READY = "preview_ready"
    APPROVED = "approved"
    PUBLISHED = "published"


@dataclass
class Job:
    job_id: str
    status: Status = Status.QUEUED
    transcript: str = ""
    translation: str = ""
    preview_path: str = ""
    approval_note: str = ""

    def advance(self, target: Status, *, value: str = "") -> None:
        order = list(Status)
        if order.index(target) < order.index(self.status):
            raise ValueError("state transitions must be monotonic")
        self.status = target
        if target is Status.TRANSCRIBED:
            self.transcript = value
        elif target is Status.TRANSLATED:
            self.translation = value
        elif target is Status.PREVIEW_READY:
            self.preview_path = value
        elif target is Status.APPROVED:
            self.approval_note = value

    def can_publish(self) -> bool:
        return self.status is Status.APPROVED
