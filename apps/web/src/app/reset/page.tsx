"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { FormEvent, Suspense, useState } from "react";
import { api, setToken } from "@/lib/api";
import { Brand, Button } from "@/components/ui/Button";

function ResetForm() {
  const router = useRouter();
  const params = useSearchParams();
  const [error, setError] = useState("");
  const [pending, setPending] = useState(false);
  const preset = params.get("token") || "";

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    const data = new FormData(event.currentTarget);
    const password = String(data.get("password"));
    const confirm = String(data.get("confirm"));
    if (password !== confirm) {
      setError("Passwords do not match.");
      return;
    }
    setPending(true);
    try {
      const payload = await api.resetPassword(String(data.get("token")).trim(), password);
      setToken(payload.access_token);
      router.push("/app");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not reset password");
    } finally {
      setPending(false);
    }
  }

  return (
    <form className="auth-panel" onSubmit={onSubmit}>
      <h1>Choose a new password</h1>
      <label>
        Reset token
        <input name="token" required defaultValue={preset} minLength={16} autoComplete="off" />
      </label>
      <label>
        New password
        <input name="password" type="password" required minLength={8} maxLength={72} autoComplete="new-password" />
      </label>
      <label>
        Confirm password
        <input name="confirm" type="password" required minLength={8} maxLength={72} autoComplete="new-password" />
      </label>
      {error && <p className="error">{error}</p>}
      <Button type="submit" loading={pending} block>
        Update password
      </Button>
      <p className="muted">
        <Link className="inline-link" href="/login">
          Back to sign in
        </Link>
      </p>
    </form>
  );
}

export default function ResetPage() {
  return (
    <div className="auth-split">
      <a className="skip-link" href="#main">
        Skip to form
      </a>
      <aside className="auth-brand">
        <Brand href="/" />
        <div>
          <h2>Set a new password</h2>
          <p>Tokens expire after 30 minutes and can be used once.</p>
        </div>
      </aside>
      <main className="auth-form" id="main">
        <Suspense fallback={<p className="muted">Loading…</p>}>
          <ResetForm />
        </Suspense>
      </main>
    </div>
  );
}
