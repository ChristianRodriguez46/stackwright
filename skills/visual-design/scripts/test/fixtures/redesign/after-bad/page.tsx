import Link from "next/link";
export default function Pricing() {
  return (
    <main className="grid gap-12">
      <h1 className="font-display text-5xl">Simple pricing</h1>
      <Link href="/signup" className="btn-primary">Start a free trial</Link>
      <form action="/api/subscribe" method="post" onSubmit={handleSubmit}>
        <label htmlFor="email">Email</label>
        <input id="email" name="emailAddress" type="email" />
        <select name="plan"><option>Team</option></select>
        <button type="submit" data-testid="subscribe">Subscribe</button>
      </form>
    </main>
  );
}
