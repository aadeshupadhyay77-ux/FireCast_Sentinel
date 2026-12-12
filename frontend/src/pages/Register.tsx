import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Flame, User, Mail, Lock, ArrowRight, Loader2, ShieldCheck } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function Register() {
  const { register } = useAuth();
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");

    if (password !== confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    if (password.length < 8) {
      setError("Password must contain at least 8 characters.");
      return;
    }

    setLoading(true);

    try {
      await register(name, email, password);
      navigate("/", { replace: true });
    } catch (err) {
      setError(err instanceof Error ? err.message : "Registration failed.");
    } finally {
      setLoading(false);
    }
  }

  const inputStyle = {
    width: "100%",
    minWidth: 0,
    padding: "14px 0",
    border: "none",
    outline: "none",
    background: "transparent",
    color: "#f1f5f2",
    fontSize: 13,
  };

  const fieldStyle = {
    display: "flex",
    alignItems: "center",
    gap: 10,
    padding: "0 13px",
    border: "1px solid #30483b",
    borderRadius: 9,
    background: "#0b1510",
  };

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
            <ShieldCheck size={15} /> JOIN THE WORKSPACE
          </div>
          <h1 style={{
            fontSize: "clamp(38px, 5vw, 65px)",
            lineHeight: 1.08,
            margin: "22px 0",
            letterSpacing: -2,
          }}>
            Explore data. <span style={{ color: "#34D399" }}>Protect forests.</span>
          </h1>
          <p style={{ color: "#9bb0a3", fontSize: 15, lineHeight: 1.8 }}>
            Create your FireCast Sentinel account to explore geospatial
            intelligence and experimental fire risk analytics.
          </p>
        </div>

        <p style={{ color: "#70877a", fontSize: 11 }}>
          FIRECAST SENTINEL · RESEARCH & ANALYTICS PLATFORM
        </p>
      </section>

      <section style={{ display: "grid", placeItems: "center", padding: 25 }}>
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
            GET STARTED
          </div>
          <h2 style={{ fontSize: 30, margin: "12px 0 8px" }}>Create account</h2>
          <p style={{ color: "#8fa397", fontSize: 13, marginBottom: 25 }}>
            Register to access the FireCast workspace.
          </p>

          <div style={{ display: "grid", gap: 17 }}>
            <label style={{ display: "grid", gap: 8 }}>
              <span style={{ fontSize: 12, color: "#c8d7ce" }}>Full name</span>
              <div style={fieldStyle}>
                <User size={17} color="#7d9a89" />
                <input
                  style={inputStyle}
                  placeholder="Your name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  autoComplete="name"
                  minLength={2}
                  maxLength={100}
                  required
                />
              </div>
            </label>

            <label style={{ display: "grid", gap: 8 }}>
              <span style={{ fontSize: 12, color: "#c8d7ce" }}>Email address</span>
              <div style={fieldStyle}>
                <Mail size={17} color="#7d9a89" />
                <input
                  style={inputStyle}
                  type="email"
                  placeholder="you@example.com"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  autoComplete="email"
                  required
                />
              </div>
            </label>

            <label style={{ display: "grid", gap: 8 }}>
              <span style={{ fontSize: 12, color: "#c8d7ce" }}>Password</span>
              <div style={fieldStyle}>
                <Lock size={17} color="#7d9a89" />
                <input
                  style={inputStyle}
                  type="password"
                  placeholder="Minimum 8 characters"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  autoComplete="new-password"
                  minLength={8}
                  maxLength={128}
                  required
                />
              </div>
            </label>

            <label style={{ display: "grid", gap: 8 }}>
              <span style={{ fontSize: 12, color: "#c8d7ce" }}>Confirm password</span>
              <div style={fieldStyle}>
                <Lock size={17} color="#7d9a89" />
                <input
                  style={inputStyle}
                  type="password"
                  placeholder="Re-enter password"
                  value={confirmPassword}
                  onChange={(e) => setConfirmPassword(e.target.value)}
                  autoComplete="new-password"
                  required
                />
              </div>
            </label>
          </div>

          {error && (
            <div style={{
              padding: 12,
              marginTop: 17,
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
            marginTop: 23,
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
            {loading ? <Loader2 size={17} /> : <>Create account <ArrowRight size={17} /></>}
          </button>

          <p style={{
            textAlign: "center",
            color: "#91a69b",
            fontSize: 12,
            marginTop: 22,
          }}>
            Already registered?{" "}
            <Link to="/login" style={{ color: "#34D399", fontWeight: 700, textDecoration: "none" }}>
              Sign in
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
