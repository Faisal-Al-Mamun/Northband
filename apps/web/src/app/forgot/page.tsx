"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { api } from "@/lib/api";
import { Brand, Button } from "@/components/ui/Button";

export default function ForgotPage() {
  const [message, setMessage] = useState("");
  const [token, setToken] = useState("");
  const [error, setError] = useState("");
  const [pending, setPending] = useState(false);

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setMessage("");
    setToken("");
    const data = new FormData(event.currentTarget);
    setPending(true);
    try {
      const result = await api.forgotPassword(String(data.get("email")).trim());
      setMessage(result.message);
      if (result.reset_token) setToken(result.reset_token);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not start a reset");
    } finally {
      setPending(false);
    }
  }

  return (
    <div className="auth-split">
      <a className="skip-link" href="#main">
        Skip to form
      </a>
      <aside className="auth-brand">
        <Brand href="/" />
        <div>
          <h2>Reset your password</h2>
          <p>If the email is registered, we send a 30-minute reset link. Locally the link also appears on this page.</p>
        </div>
      </aside>
      <main className="auth-form" id="main">
        <form className="auth-panel" onSubmit={onSubmit}>
          <h1>Forgot password</h1>
          <label>
            Email
            <input name="email" type="email" required autoComplete="email" maxLength={255} />
          </label>
          {error && <p className="error">{error}</p>}
          {message && <p className="muted">{message}</p>}
          {token && (
            <p className="helper">
              Development token: <Link className="inline-link" href={`/reset?token=${encodeURIComponent(token)}`}>open reset form</Link>
            </p>
          )}
          <Button type="submit" loading={pending} block>
            Send reset link
          </Button>
          <p className="muted">
            <Link className="inline-link" href="/login">
              Back to sign in
            </Link>
          </p>
        </form>
      </main>
    </div>
  );
}
