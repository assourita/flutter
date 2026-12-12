import { useState, type FormEvent } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { useAuth } from "@/features/auth/AuthContext";

export function LoginPage() {
  const { login, user, loading } = useAuth();
  const navigate = useNavigate();
  const [username, setUsername] = useState("apprenant");
  const [password, setPassword] = useState("apprendre2026");
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  if (!loading && user) {
    return <Navigate to="/dashboard" replace />;
  }

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setError("");
    setSubmitting(true);
    try {
      await login(username.trim(), password);
      navigate("/dashboard");
    } catch {
      setError("Identifiants invalides. Vérifie ton nom d'utilisateur et ton mot de passe.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="relative flex min-h-screen items-center justify-center overflow-hidden bg-[#F5F7FB] px-4">
      <div className="absolute -top-24 -left-24 h-72 w-72 rounded-full bg-[#5266D5]/15 blur-3xl" />
      <div className="absolute -right-16 -bottom-24 h-80 w-80 rounded-full bg-[#3548A9]/10 blur-3xl" />

      <Card className="relative w-full max-w-md p-7">
        <div className="mb-7">
          <div className="inline-flex items-center gap-2 rounded-full bg-primary-soft px-3 py-1 text-xs font-semibold text-primary">
            Flutter Learning Studio
          </div>
          <h1 className="mt-4 text-3xl font-semibold text-text">Bon retour</h1>
          <p className="mt-2 text-sm leading-6 text-secondary">
            Connecte-toi pour reprendre ta préparation à l'examen Flutter du 14 décembre 2026.
          </p>
        </div>

        <form className="space-y-4" onSubmit={onSubmit}>
          <label className="block text-sm">
            <span className="mb-1.5 block font-medium text-text">Identifiant</span>
            <input
              className="w-full rounded-xl border border-border bg-background px-3 py-2.5 outline-none ring-primary focus:ring-2"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              autoComplete="username"
              required
            />
          </label>

          <label className="block text-sm">
            <span className="mb-1.5 block font-medium text-text">Mot de passe</span>
            <div className="flex gap-2">
              <input
                className="w-full rounded-xl border border-border bg-background px-3 py-2.5 outline-none ring-primary focus:ring-2"
                type={showPassword ? "text" : "password"}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                autoComplete="current-password"
                required
              />
              <Button type="button" variant="secondary" onClick={() => setShowPassword((v) => !v)}>
                {showPassword ? "Masquer" : "Voir"}
              </Button>
            </div>
          </label>

          {error ? <p className="text-sm text-error">{error}</p> : null}

          <Button className="w-full" size="lg" type="submit" disabled={submitting}>
            {submitting ? "Connexion..." : "Se connecter"}
          </Button>
        </form>
      </Card>
    </div>
  );
}
