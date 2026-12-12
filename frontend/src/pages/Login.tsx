import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Flame, Mail, Lock, ArrowRight, ShieldCheck, Loader2 } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setLoading(true);

    try {
      await login(email, password);
      navigate("/", { replace: true });
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to login.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{
      minHeight: "100vh",
      display: "grid",
      gridTemplateColumns: "1fr 1fr",
      background: "#0b1410",
      color: "#e8f0eb",
    }}>
      <section style={{
        padding: "clamp(28px, 6vw, 76px)",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        background: "radial-gradient(ellipse at 20% 20%, #174332 0%, #0d2118 42%, #0b1410 78%)",
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <div style={{
            width: 44,
            height: 44,
            display: "grid",
            placeItems: "center",
            borderRadius: 12,
            background: "#10B981",
            color: "#07150f",
          }}>
            <Flame size={25} />
          </div>
          <div>
            <strong style={{ fontSize: 20, letterSpacing: 1 }}>FIRECAST</strong>
            <div style={{ color: "#8ca99a", fontSize: 10, letterSpacing: 3 }}>SENTINEL</div>
          </div>
        </div>

        <div style={{ maxWidth: 510, margin: "65px 0" }}>
          <div style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 8,
            color: "#6ee7b7",
            fontSize: 11,
            letterSpacing: 2,
            fontWeight: 700,
          }}>
            <ShieldCheck size={15} /> SECURE ACCESS PORTAL
          </div>
          <h1 style={{
            fontSize: "clamp(38px, 5vw, 65px)",
            lineHeight: 1.08,
            margin: "22px 0",
            letterSpacing: -2,
          }}>
            Intelligence for a <span style={{ color: "#34D399" }}>safer forest.</span>
          </h1>
          <p style={{ color: "#9bb0a3", fontSize: 15, lineHeight: 1.8 }}>
            Access environmental intelligence, historical fire observations
            and experimental machine learning insights for Uttarakhand.
          </p>
        </div>

        <p style={{ color: "#70877a", fontSize: 11 }}>
          FIRECAST SENTINEL · RESEARCH & ANALYTICS PLATFORM
        </p>
      </section>

      <section style={{
        display: "grid",
        placeItems: "center",
        padding: 25,
      }}>
        <form onSubmit={handleSubmit} style={{
          width: "100%",
          maxWidth: 410,
          padding: "clamp(24px, 4vw, 40px)",
          border: "1px solid #263b30",
          borderRadius: 18,
          background: "#111d17",
          boxShadow: "0 25px 80px rgba(0,0,0,0.25)",
        }}>
          <div style={{ color: "#34D399", fontSize: 11, letterSpacing: 2, fontWeight: 700 }}>
            WELCOME BACK
          </div>
          <h2 style={{ fontSize: 30, margin: "12px 0 8px" }}>Sign in</h2>
          <p style={{ color: "#8fa397", fontSize: 13, marginBottom: 30 }}>
            Enter your credentials to access your workspace.
          </p>

          <label style={{ display: "grid", gap: 9, marginBottom: 20 }}>
            <span style={{ fontSize: 12, color: "#c8d7ce" }}>Email address</span>
            <div style={{
              display: "flex",
              alignItems: "center",
              gap: 10,
              padding: "0 13px",
              border: "1px solid #30483b",
              borderRadius: 9,
              background: "#0b1510",
            }}>
              <Mail size={17} color="#7d9a89" />
              <input
                type="email"
                required
                autoComplete="email"
                placeholder="you@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                style={{
                  width: "100%",
                  minWidth: 0,
                  padding: "14px 0",
                  border: "none",
                  outline: "none",
                  background: "transparent",
                  color: "#f1f5f2",
                  fontSize: 13,
                }}
              />
            </div>
          </label>

          <label style={{ display: "grid", gap: 9, marginBottom: 22 }}>
            <span style={{ fontSize: 12, color: "#c8d7ce" }}>Password</span>
            <div style={{
              display: "flex",
              alignItems: "center",
              gap: 10,
              padding: "0 13px",
              border: "1px solid #30483b",
              borderRadius: 9,
              background: "#0b1510",
            }}>
              <Lock size={17} color="#7d9a89" />
              <input
                type="password"
                required
                autoComplete="current-password"
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                style={{
                  width: "100%",
                  minWidth: 0,
                  padding: "14px 0",
                  border: "none",
                  outline: "none",
                  background: "transparent",
                  color: "#f1f5f2",
                  fontSize: 13,
                }}
              />
            </div>
          </label>

          {error && (
            <div style={{
              padding: 12,
              marginBottom: 18,
              borderRadius: 8,
              background: "rgba(248,113,113,0.1)",
              color: "#fca5a5",
              fontSize: 12,
            }}>
              {error}
            </div>
          )}

          <button type="submit" disabled={loading} style={{
            width: "100%",
            padding: 14,
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            gap: 9,
            border: "none",
            borderRadius: 9,
            background: "#10B981",
            color: "#07150f",
            fontWeight: 750,
            cursor: loading ? "wait" : "pointer",
          }}>
            {loading ? <Loader2 size={17} /> : <>Sign in to workspace <ArrowRight size={17} /></>}
          </button>

          <p style={{
            textAlign: "center",
            color: "#91a69b",
            fontSize: 12,
            marginTop: 25,
          }}>
            New to FireCast?{" "}
            <Link to="/register" style={{ color: "#34D399", fontWeight: 700, textDecoration: "none" }}>
              Create account
            </Link>
          </p>
        </form>
      </section>

      <style>{`
        @media (max-width: 760px) {
          main { grid-template-columns: 1fr !important; }
          main > section:first-child { display: none !important; }
          main > section:last-child { min-height: 100vh; }
        }
      `}</style>
    </main>
  );
}
