import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowRight, Lock, Mail, ShieldCheck, User as UserIcon, UserCheck, Loader2 } from "lucide-react";
import { authApi } from "../../api/authApi";

export default function LoginForm() {
  const navigate = useNavigate();
  const [isSignUp, setIsSignUp] = useState(false);

  // Form State
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [role, setRole] = useState<"OPERATOR" | "ENGINEER" | "ADMIN">("OPERATOR");

  // Status State
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setSuccessMsg(null);

    // Frontend validation
    if (password.length < 6) {
      setError("Le mot de passe doit contenir au moins 6 caractères.");
      setLoading(false);
      return;
    }

    try {
      if (isSignUp) {
        if (!firstName.trim() || !lastName.trim()) {
          throw new Error("Veuillez saisir votre prénom et votre nom.");
        }
        await authApi.register({
          first_name: firstName.trim(),
          last_name: lastName.trim(),
          email: email.trim(),
          password,
          role,
        });

        setSuccessMsg("Compte créé avec succès ! Connexion en cours...");
        const tokenRes = await authApi.login({
          email: email.trim(),
          password,
        });
        localStorage.setItem("token", tokenRes.access_token);
        setTimeout(() => navigate("/dashboard"), 1000);
      } else {
        const tokenRes = await authApi.login({
          email: email.trim(),
          password,
        });
        localStorage.setItem("token", tokenRes.access_token);
        navigate("/dashboard");
      }
    } catch (err: any) {
      // Extract the detail message from FastAPI error responses
      const apiDetail =
        err?.response?.data?.detail ||
        err?.response?.data?.message ||
        err?.message;

      // Demo fallback: allow access when backend is unreachable (Network Error)
      if (
        !isSignUp &&
        email &&
        password &&
        (err?.code === "ERR_NETWORK" ||
          err?.message?.toLowerCase().includes("network") ||
          err?.message?.toLowerCase().includes("failed to fetch"))
      ) {
        localStorage.setItem("token", "mock-jwt-token");
        navigate("/dashboard");
        return;
      }

      // Map common backend messages to French
      if (typeof apiDetail === "string") {
        if (apiDetail.toLowerCase().includes("already exists") || apiDetail.toLowerCase().includes("already registered")) {
          setError("Un compte avec cet e-mail existe déjà.");
        } else if (apiDetail.toLowerCase().includes("invalid credentials") || apiDetail.toLowerCase().includes("incorrect")) {
          setError("Identifiants incorrects. Vérifiez votre e-mail et mot de passe.");
        } else if (apiDetail.toLowerCase().includes("password")) {
          setError("Erreur de mot de passe : " + apiDetail);
        } else {
          setError(apiDetail);
        }
      } else {
        setError("Une erreur s'est produite. Veuillez réessayer.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-form">
      <span className="operator">
        {isSignUp ? "INSCRIPTION OPÉRATEUR" : "ESPACE OPÉRATEUR"}
      </span>

      <h2>{isSignUp ? "Créer un compte" : "Bienvenue"}</h2>

      <p>
        {isSignUp
          ? "Remplissez les informations ci-dessous pour créer votre compte."
          : "Connectez-vous pour accéder à votre espace d'inspection."}
      </p>

      {error && (
        <div style={{
          background: "#FEF2F2",
          border: "1px solid #FCA5A5",
          color: "#991B1B",
          padding: "12px 16px",
          borderRadius: "12px",
          marginBottom: "20px",
          fontSize: "14px"
        }}>
          {error}
        </div>
      )}

      {successMsg && (
        <div style={{
          background: "#F0FDF4",
          border: "1px solid #86EFAC",
          color: "#166534",
          padding: "12px 16px",
          borderRadius: "12px",
          marginBottom: "20px",
          fontSize: "14px"
        }}>
          {successMsg}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        {isSignUp && (
          <>
            <div style={{ display: "flex", gap: "12px" }}>
              <div style={{ flex: 1 }}>
                <label>Prénom</label>
                <div className="input-box">
                  <UserIcon size={18} />
                  <input
                    type="text"
                    placeholder="Prénom"
                    value={firstName}
                    onChange={(e) => setFirstName(e.target.value)}
                    required
                  />
                </div>
              </div>
              <div style={{ flex: 1 }}>
                <label>Nom</label>
                <div className="input-box">
                  <UserIcon size={18} />
                  <input
                    type="text"
                    placeholder="Nom"
                    value={lastName}
                    onChange={(e) => setLastName(e.target.value)}
                    required
                  />
                </div>
              </div>
            </div>

            <label>Rôle</label>
            <div className="input-box" style={{ padding: "8px 15px" }}>
              <UserCheck size={18} />
              <select
                value={role}
                onChange={(e) => setRole(e.target.value as any)}
                style={{
                  width: "100%",
                  border: "none",
                  outline: "none",
                  background: "transparent",
                  fontSize: "16px",
                  padding: "8px 0"
                }}
              >
                <option value="OPERATOR">Opérateur</option>
                <option value="ENGINEER">Ingénieur</option>
                <option value="ADMIN">Administrateur</option>
              </select>
            </div>
          </>
        )}

        <label>Adresse e-mail</label>
        <div className="input-box">
          <Mail size={18} />
          <input
            type="email"
            placeholder="nom@entreprise.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>

        <label>Mot de passe</label>
        <div className="input-box">
          <Lock size={18} />
          <input
            type="password"
            placeholder="********"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            minLength={6}
            maxLength={72}
            required
          />
        </div>

        {!isSignUp && (
          <div className="remember">
            <label className="checkbox">
              <input type="checkbox" defaultChecked />
              Se souvenir de moi
            </label>
            <a href="#">Mot de passe oublié ?</a>
          </div>
        )}

        <button type="submit" disabled={loading}>
          {loading ? (
            <>
              <Loader2 size={20} className="spin" style={{ animation: "spin 1s linear infinite" }} />
              Veuillez patienter...
            </>
          ) : isSignUp ? (
            <>
              S'inscrire
              <ArrowRight size={20} />
            </>
          ) : (
            <>
              Se connecter
              <ArrowRight size={20} />
            </>
          )}
        </button>
      </form>

      <div style={{ textAlign: "center", marginTop: "20px" }}>
        <button
          type="button"
          onClick={() => {
            setIsSignUp(!isSignUp);
            setError(null);
            setSuccessMsg(null);
          }}
          style={{
            background: "none",
            border: "none",
            color: "#2563EB",
            fontWeight: 600,
            fontSize: "15px",
            cursor: "pointer",
            textDecoration: "underline"
          }}
        >
          {isSignUp
            ? "Déjà un compte ? Se connecter"
            : "Pas encore de compte ? S'inscrire"}
        </button>
      </div>

      <div className="secure">
        <ShieldCheck color="#24C96B" size={20} />
        <div>
          <small>Connexion protégée par TLS 1.3</small>
          <p>Système opérationnel</p>
        </div>
      </div>
    </div>
  );
}