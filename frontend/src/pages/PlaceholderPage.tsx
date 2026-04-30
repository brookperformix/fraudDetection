import { Link } from "react-router-dom";

export interface PlaceholderPageProps {
  title: string;
}

/** Simple stand-in route target for menu links until real pages exist. */
export default function PlaceholderPage({ title }: PlaceholderPageProps) {
  return (
    <main className="app">
      <h1>{title}</h1>
      <p className="muted">
        <Link to="/dashboard">Back to dashboard</Link>
      </p>
    </main>
  );
}
