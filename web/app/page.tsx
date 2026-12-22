// Illustrative Next.js/React/TypeScript snippet (not a full app).
// Next.js delivers the experience: SSR/ISR for SEO + fresh price/stock,
// accessible components; GraphQL is the data contract for this page.
type Rec = { book_id: string; title: string; score: number; attribution_url: string };
export default async function Page() {
  const res = await fetch("https://publisher.example/graphql", { method: "POST",
    body: JSON.stringify({ query: `{ recommendations(theme:"grief", tone:["light","funny"], source:"claude"){ book_id title score attribution_url } }` }) });
  const { data } = await res.json();
  return (<main><h1>Recommended for you</h1><ul>
    {data.recommendations.map((r: Rec) => (
      <li key={r.book_id}><a href={r.attribution_url}>{r.title}</a></li>))}
  </ul></main>);
}
