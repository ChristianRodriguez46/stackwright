import Link from "next/link";
import { SignupForm } from "./signup-form";
export default function Pricing() {
  const [open, setOpen] = useState(false);
  return (
    <main className="grid gap-12">
      <h1 className="font-display text-5xl">
        Pricing for small teams
      </h1>
      <Link
        href="/signup"
        data-testid="cta-signup"
        className="btn-primary"
      >Start a free trial</Link>
      <a className="text-muted" href="https://example.com/terms">Terms</a>
      <button className="btn-ghost" onClick={() =>   setOpen(true)} aria-controls="faq-panel">Show questions</button>
      <div id="faq-panel" hidden={!open}>...</div>
      <SignupForm />
      <h2>Questions</h2>
    </main>
  );
}
