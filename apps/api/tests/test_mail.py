from email.message import EmailMessage

from app.services.mail import (
    build_reset_link,
    build_reset_message,
    deliver_password_reset,
    smtp_ready,
)


class FakeSMTP:
    instances: list["FakeSMTP"] = []

    def __init__(self, host: str, port: int, timeout: int = 15) -> None:
        self.host = host
        self.port = port
        self.timeout = timeout
        self.tls = False
        self.user = ""
        self.sent: list[EmailMessage] = []
        FakeSMTP.instances.append(self)

    def __enter__(self) -> "FakeSMTP":
        return self

    def __exit__(self, *_exc: object) -> None:
        return None

    def starttls(self) -> None:
        self.tls = True

    def login(self, user: str, password: str) -> None:
        self.user = user
        self.password = password

    def send_message(self, message: EmailMessage) -> None:
        self.sent.append(message)


def test_reset_link_uses_public_url() -> None:
    assert build_reset_link("http://localhost:3000/", "abc") == "http://localhost:3000/reset?token=abc"


def test_smtp_ready_needs_host_and_sender() -> None:
    assert smtp_ready("", "northband@example.com") is False
    assert smtp_ready("smtp.example.com", "") is False
    assert smtp_ready("smtp.example.com", "northband@example.com") is True


def test_deliver_password_reset_logs_when_smtp_missing() -> None:
    FakeSMTP.instances.clear()
    sent = deliver_password_reset(
        "demo@northband.app",
        "tok-1",
        public_url="http://localhost:3000",
        host="",
        sender="",
        smtp_factory=FakeSMTP,
    )
    assert sent is False
    assert FakeSMTP.instances == []


def test_deliver_password_reset_sends_starttls_mail() -> None:
    FakeSMTP.instances.clear()
    sent = deliver_password_reset(
        "demo@northband.app",
        "tok-2",
        public_url="http://localhost:3000",
        host="smtp.example.com",
        port=587,
        sender="northband@example.com",
        user="mailer",
        password="secret",
        smtp_factory=FakeSMTP,
    )
    assert sent is True
    client = FakeSMTP.instances[-1]
    assert client.host == "smtp.example.com"
    assert client.port == 587
    assert client.tls is True
    assert client.user == "mailer"
    assert len(client.sent) == 1
    body = str(client.sent[0].get_content())
    assert "http://localhost:3000/reset?token=tok-2" in body
    assert client.sent[0]["To"] == "demo@northband.app"


def test_reset_message_names_the_expiry() -> None:
    message = build_reset_message(
        "demo@northband.app",
        "northband@example.com",
        "http://localhost:3000/reset?token=abc",
    )
    assert message["Subject"] == "Reset your Northband password"
    assert "30 minutes" in str(message.get_content())
