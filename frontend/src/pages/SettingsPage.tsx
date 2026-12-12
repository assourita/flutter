import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Card } from "@/components/ui/Card";
import { useAuth } from "@/features/auth/AuthContext";

export function SettingsPage() {
  const { user, logout } = useAuth();
  const { openMobileNav } = usePageChrome();

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Paramètres"
        subtitle="Profil et préférences"
        onMenuClick={openMobileNav}
      />
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <h3 className="font-semibold">Profil</h3>
          <dl className="mt-4 space-y-2 text-sm">
            <div className="flex justify-between gap-4">
              <dt className="text-secondary">Nom</dt>
              <dd>{user?.full_name}</dd>
            </div>
            <div className="flex justify-between gap-4">
              <dt className="text-secondary">Email</dt>
              <dd>{user?.email}</dd>
            </div>
            <div className="flex justify-between gap-4">
              <dt className="text-secondary">Identifiant</dt>
              <dd>{user?.username}</dd>
            </div>
          </dl>
        </Card>
        <Card>
          <h3 className="font-semibold">Sécurité</h3>
          <p className="mt-3 text-sm text-secondary">
            La modification du mot de passe et les préférences IA avancées arriveront ensuite.
          </p>
          <button
            type="button"
            onClick={() => void logout()}
            className="mt-5 rounded-xl bg-error px-4 py-2 text-sm font-medium text-white"
          >
            Se déconnecter
          </button>
        </Card>
      </div>
    </div>
  );
}
