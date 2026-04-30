import { useNavigate } from "react-router-dom";

export default function LoginPage() {
  const navigate = useNavigate();

  return (
    <main className="app">
      <h1>City Engineering Assistant</h1>
      <p className="muted">Research support for infrastructure improvement projects.</p>
      <div className="login-actions">
        <button type="button" className="btn-primary" onClick={() => navigate("/dashboard")}>
          Login
        </button>
      </div>
    </main>
  );
}
