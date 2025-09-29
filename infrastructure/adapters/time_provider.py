from datetime import UTC, datetime

from application.ports.time_provider import TimeProvider


class TimeProviderImpl(TimeProvider):
    """Класс реализующий работу с временем."""

    def current_time(self) -> datetime:
        return datetime.now(UTC).replace(tzinfo=UTC)

    def current_timestamp(self) -> str:
        return datetime.now(UTC).strftime("%y-%m-%dT%H-%M-%S")

    def current_epoch_unix_timestamp(self) -> int:
        if self.current_time().microsecond == 0:
            return int(self.current_time().timestamp())
        else:
            return int(self.current_time().timestamp() * 1000)
