import Link from "next/link";
export default function Pricing() {
  const [open, setOpen] = useState(false);
  return (
    <main>
      <h1>Pricing for small teams</h1>
      <Link href="/signup" data-testid="cta-signup">Start a free trial</Link>
      <a href="https://example.com/terms">Terms</a>
      <button onClick={() => setOpen(true)} aria-controls="faq-panel">Show questions</button>
      <div id="faq-panel" hidden={!open}>...</div>
      <form action="/api/subscribe" method="post" onSubmit={handleSubmit}>
        <label htmlFor="email">Email</label>
        <input id="email" name="email" type="email" />
        <select name="plan"><option>Team</option></select>
        <button type="submit" data-testid="subscribe">Subscribe</button>
      </form>
      <h2>Questions</h2>
    </main>
  );
}
