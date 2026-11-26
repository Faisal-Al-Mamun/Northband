"""Transactional mail. SMTP when configured; otherwise log the reset link in development."""

from __future__ import annotations

import logging
import smtplib
from email.message import EmailMessage
from typing import Any, Callable

logger = logging.getLogger("northband.mail")

SmtpFactory = Callable[..., Any]


def build_reset_link(public_url: str, token: str) -> str:
    return f"{public_url.rstrip('/')}/reset?token={token}"


def smtp_ready(host: str = "", sender: str = "") -> bool:
    return bool(host.strip() and sender.strip())


def build_reset_message(to_email: str, sender: str, link: str) -> EmailMessage:
    message = EmailMessage()
    message["Subject"] = "Reset your Northband password"
    message["From"] = sender
    message["To"] = to_email
    message.set_content(
        "Use this link to choose a new password. It expires in 30 minutes.\n\n"
        f"{link}\n\n"
        "If you did not ask for this, you can ignore the email."
    )
    return message


def deliver_password_reset(
    to_email: str,
    token: str,
    *,
    public_url: str,
    host: str = "",
    port: int = 587,
    sender: str = "",
    user: str = "",
    password: str = "",
    production: bool = False,
    smtp_factory: SmtpFactory | None = None,
) -> bool:
    """Send a reset mail when SMTP is configured. Host-safe: no settings import."""
    link = build_reset_link(public_url, token)
    if not smtp_ready(host, sender):
        if production:
            logger.warning("Password reset issued but SMTP is not configured")
        else:
            logger.info("Password reset for %s: %s", to_email, link)
        return False
    message = build_reset_message(to_email, sender, link)
    factory = smtp_factory or (smtplib.SMTP_SSL if port == 465 else smtplib.SMTP)
    with factory(host, port, timeout=15) as client:
        if port == 587:
            client.starttls()
        if user:
            client.login(user, password)
        client.send_message(message)
    logger.info("Password reset emailed to %s", to_email)
    return True


def send_password_reset(to_email: str, token: str) -> bool:
    from app.config import settings

    return deliver_password_reset(
        to_email,
        token,
        public_url=settings.app_public_url,
        host=settings.smtp_host,
        port=settings.smtp_port,
        sender=settings.smtp_from,
        user=settings.smtp_user,
        password=settings.smtp_password,
        production=settings.is_production,
    )
