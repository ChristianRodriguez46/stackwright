export function SignupForm() {
  return (
    <form method="post" action="/api/subscribe" onSubmit={handleSubmit} className="card">
      <label htmlFor="email">Email</label>
      <input id="email" type="email" name="email" className="field" />
      <select name="plan" className="field"><option>Team</option></select>
      <button type="submit" data-testid="subscribe" className="btn-primary">Subscribe</button>
    </form>
  );
}
